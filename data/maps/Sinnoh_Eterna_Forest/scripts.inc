Sinnoh_Eterna_Forest_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, LegendsPlates_Load_Sinnoh_Eterna_Forest
	.byte 0

@ Project asset/travel notice.
HyperSinnoh_36_53_Eterna_Forest_EventScript_Construction::
	lock
	faceplayer
	msgbox HyperSinnoh_36_53_Eterna_Forest_EventScript_Construction_Text, MSGBOX_DEFAULT
	release
	end
HyperSinnoh_36_53_Eterna_Forest_EventScript_Construction_Text:
	.string "This area is under construction.\pPlease check back later!$"

LegendsPlates_Load_Sinnoh_Eterna_Forest:
	special LegendsPlates_PrepareMap
	end
