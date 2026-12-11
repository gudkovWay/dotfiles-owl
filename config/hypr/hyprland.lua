-- CachyOS Hyprland Configuration

require("config.animations")
require("config.autostart")
require("config.colors")
require("config.decorations")
require("config.variables")
require("config.environment")
require("config.inputs")
require("config.binds")
require("config.agent_workspace_gallery").apply()
require("config.misc")
require("config.monitors")
require("config.windowrules")
require("config.workspaces")
require("config.gaming")

-- For Noctalia Color templates
require("noctalia").apply_theme()

require("config.system_design_frame").apply()

-- Оболочка: Noctalia v5.7.0 (автозапуск в autostart.lua, байнды поверх binds.lua).
-- Для отката к quickshell вернуть require("config.quickshell").
require("config.noctalia_binds")
