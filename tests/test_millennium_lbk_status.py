import importlib.util
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('millennium_lbk_query', ROOT / 'millennium-plugin/backend/lbk_query.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class LbkStatusTests(unittest.TestCase):
    def test_linux_protocol_status_distinguishes_missing_and_unknown(self):
        with patch.object(module.sys, 'platform', 'linux'), patch.object(module.shutil, 'which', return_value='/usr/bin/xdg-mime'), patch.object(module.subprocess, 'run') as run:
            run.return_value = SimpleNamespace(returncode=0, stdout='lbk.desktop\n')
            self.assertIs(module._registered_lbk_handler(), True)
            run.return_value.stdout = ''
            self.assertIs(module._registered_lbk_handler(), False)
            run.return_value.returncode = 1
            self.assertIsNone(module._registered_lbk_handler())

    def test_missing_handler_stops_launch_before_catalog_lookup(self):
        with patch.object(module, '_registered_lbk_handler', return_value=False):
            self.assertEqual(module.launch_translation('123', 'test')['error'], 'not_installed')

    def test_millennium_lua_backend_compiles_with_return_last_and_fallback(self):
        lua_path = ROOT / 'millennium-plugin/backend/main.lua'
        lua_src = lua_path.read_text(encoding='utf-8')
        return_idx = lua_src.rfind('\nreturn {')
        self.assertGreater(return_idx, 0)
        trailing = lua_src[return_idx:]
        self.assertNotIn('\nfunction ', trailing)
        self.assertIn('check_lbk_handler_fallback', lua_src)
        self.assertIn('GetLbkStatus', lua_src[:return_idx])

        luac = shutil.which('luac') or shutil.which('luajit')
        if luac:
            if Path(luac).name == 'luajit':
                proc = subprocess.run([luac, '-e', f"assert(loadfile({str(lua_path)!r}))"], capture_output=True, text=True)
            else:
                proc = subprocess.run([luac, '-p', str(lua_path)], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_luajit_ffi_reads_lbk_sqlite_without_python(self):
        luajit = shutil.which('luajit')
        if not luajit:
            self.skipTest('luajit unavailable')
        lua_path = ROOT / 'millennium-plugin/backend/main.lua'
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            lbk = t / '.config' / 'lbk-launcher'
            (lbk / 'installation-cache').mkdir(parents=True)
            (lbk / 'achievement-strings').mkdir(parents=True)
            steam_ws = t / '.local' / 'share' / 'Steam' / 'steamapps' / 'workshop'
            steam_ws.mkdir(parents=True)
            (steam_ws / 'appworkshop_367520.acf').write_text('"AppWorkshop" { "WorkshopItemsInstalled" { "998877" { "size" "123" } } }', encoding='utf-8')
            (lbk / 'installation-cache' / 'tr1.json').write_text(json.dumps({'gameId': 'tr1', 'version': '1.0'}), encoding='utf-8')
            (lbk / 'achievement-strings' / '367520.json').write_text(json.dumps({'format': 1, 'appid': 367520, 'strings': {'ACH_1': {'name': 'UA', 'desc': 'D'}}}), encoding='utf-8')

            conn = sqlite3.connect(lbk / 'lbk.db')
            conn.execute("""CREATE TABLE games (
                id TEXT PRIMARY KEY, steam_app_id INTEGER, slug TEXT, name TEXT, team TEXT,
                version TEXT, translation_progress INTEGER, voice_progress INTEGER,
                voice_archive_path TEXT, achievements_archive_path TEXT, ai INTEGER,
                workshop_id TEXT, status TEXT, approved INTEGER, hide INTEGER, user_unlocked INTEGER, downloads INTEGER
            )""")
            conn.execute("INSERT INTO games VALUES ('tr1', 367520, 'hollow knight', 'Hollow Knight', 'Team / UA', '1.1', 100, NULL, NULL, 'ach.zip', 0, NULL, NULL, 1, 0, 0, 500)")
            conn.execute("INSERT INTO games VALUES ('tr2', 367520, 'hk-ws', 'Hollow Knight', 'WS Team', '2.0', 90, 50, 'v.zip', NULL, 0, '998877', NULL, 1, 0, 0, 100)")
            conn.execute("INSERT INTO games VALUES ('tr_hidden', 367520, 'hidden', 'Hidden', 'T', '1.0', 100, NULL, NULL, NULL, 0, NULL, NULL, 1, 1, 0, 999)")
            conn.commit()
            conn.close()

            probe = f"""
local tmp = {json.dumps(str(t))}
local function exec_ok(cmd)
    local r = os.execute(cmd)
    return r == true or r == 0
end
package.preload["millennium"] = function() return {{ ready = function() end }} end
package.preload["logger"] = function() return {{ info = function() end, warn = function() end }} end
package.preload["http"] = function() return {{ get = function() return {{ status = 404, body = "" }} end }} end
package.preload["fs"] = function()
    return {{
        is_directory = function(p) return exec_ok('test -d "' .. p .. '"') end,
        exists = function(p) return exec_ok('test -e "' .. p .. '"') end,
        list = function(p)
            local out = {{}}
            local pipe = io.popen('ls -A1 "' .. p .. '" 2>/dev/null')
            for line in pipe:lines() do table.insert(out, {{ name = line, path = p .. "/" .. line }}) end
            pipe:close()
            return out
        end,
    }}
end
package.preload["utils"] = function()
    return {{
        getenv = function(k) if k == "HOME" then return tmp end return nil end,
        get_backend_path = function() return "" end,
        time = os.time,
        trim = function(s) return (tostring(s or ""):gsub("^%s+", ""):gsub("%s+$", "")) end,
        read_file = function(p) local f = io.open(p, "rb"); if not f then return nil end local c = f:read("*a"); f:close(); return c end,
        exec = function(cmd) if cmd:find("xdg%-mime") then return "lbk.desktop\\n", 0 end return "", 1 end,
    }}
end
local function jenc(v)
    if v == nil then return "null" end
    local tp = type(v)
    if tp == "boolean" or tp == "number" then return tostring(v) end
    if tp == "string" then return string.format("%q", v) end
    if tp == "table" then
        local parts = {{}}
        if #v > 0 then
            for i = 1, #v do parts[#parts + 1] = jenc(v[i]) end
            return "[" .. table.concat(parts, ",") .. "]"
        end
        for k, val in pairs(v) do parts[#parts + 1] = jenc(tostring(k)) .. ":" .. jenc(val) end
        return "{{" .. table.concat(parts, ",") .. "}}"
    end
    return "null"
end
package.preload["json"] = function()
    return {{
        null = {{}},
        encode = jenc,
        decode = function(s)
            if type(s) ~= "string" or s == "" then return nil end
            if s:find('"gameId"') then return {{ gameId = "tr1", version = "1.0" }} end
            if s:find('"format"') then return {{ format = 1, appid = 367520, strings = {{ ACH_1 = {{ name = "UA", desc = "D" }} }} }} end
            return nil
        end,
    }}
end
dofile({json.dumps(str(lua_path))})
print(GetLbkData(true))
"""
            script = t / 'probe.lua'
            script.write_text(probe, encoding='utf-8')
            proc = subprocess.run([luajit, str(script)], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            data = json.loads(proc.stdout)
            if not data.get('available'):
                self.skipTest('libsqlite3 shared library unavailable for LuaJIT FFI')
            self.assertTrue(data['db_found'])
            entry = data['games']['367520']
            self.assertTrue(entry['installed'])
            self.assertTrue(entry['has_update'])
            self.assertTrue(entry['has_voice'])
            by_id = {item['id']: item for item in entry['translations']}
            self.assertEqual(set(by_id.keys()), {'tr1', 'tr2'})
            self.assertTrue(by_id['tr1']['has_update'])
            self.assertTrue(by_id['tr2']['workshop_installed'])
            self.assertEqual(by_id['tr1']['deep_link'], 'lbk://games/hollow%20knight/Team%20%2F%20UA')
            self.assertEqual(data['achievements']['apps']['367520']['ACH_1']['name'], 'UA')

    def test_steam_root_candidates_handles_windows_reg_gsub_without_table_insert_error(self):
        luajit = shutil.which('luajit')
        if not luajit:
            self.skipTest('luajit unavailable')
        lua_path = ROOT / 'millennium-plugin/backend/main.lua'
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            lbk = t / 'lbk-launcher'
            (lbk / 'installation-cache').mkdir(parents=True)
            conn = sqlite3.connect(lbk / 'lbk.db')
            conn.execute("CREATE TABLE games (id TEXT PRIMARY KEY, steam_app_id INTEGER, slug TEXT, name TEXT, team TEXT)")
            conn.execute("INSERT INTO games VALUES ('tr1', 730, 'cs2', 'Counter-Strike 2', 'Team')")
            conn.commit()
            conn.close()

            probe = f"""
local tmp = {json.dumps(str(t))}
package.preload["millennium"] = function() return {{ ready = function() end }} end
package.preload["logger"] = function() return {{ info = function() end, warn = function(_, m) error(m) end }} end
package.preload["http"] = function() return {{ get = function() return {{ status = 404, body = "" }} end }} end
package.preload["fs"] = function()
    return {{
        is_directory = function(p) return p == (tmp .. "\\\\lbk-launcher") or p == tmp end,
        exists = function(p) return p == (tmp .. "\\\\lbk-launcher\\\\lbk.db") end,
        list = function() return {{}} end,
    }}
end
package.preload["utils"] = function()
    return {{
        getenv = function(k) if k == "APPDATA" or k == "PROGRAMFILES(X86)" then return tmp end return nil end,
        get_backend_path = function() return "" end,
        time = os.time,
        trim = function(s) return (tostring(s or ""):gsub("^%s+", ""):gsub("%s+$", "")) end,
        read_file = function() return nil end,
        exec = function(cmd)
            if cmd:find("SteamPath") then
                return "HKEY_CURRENT_USER\\\\Software\\\\Valve\\\\Steam\\n    SteamPath    REG_SZ    " .. tmp .. "/Steam\\n", 0
            end
            return "", 1
        end,
    }}
end
package.preload["json"] = function()
    return {{
        null = {{}},
        encode = function(v)
            if type(v) ~= "table" then return tostring(v) end
            return "{{\\"available\\":" .. tostring(v.available) .. "}}"
        end,
        decode = function() return nil end,
    }}
end
dofile({json.dumps(str(lua_path))})
print(GetLbkData(true))
"""
            script = t / 'win_probe.lua'
            script.write_text(probe, encoding='utf-8')
            proc = subprocess.run([luajit, str(script)], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn('available', proc.stdout)
