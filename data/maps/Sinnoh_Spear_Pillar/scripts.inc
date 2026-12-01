Sinnoh_Spear_Pillar_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, LegendsPlates_Load_Sinnoh_Spear_Pillar
	.byte 0

@ Project asset/travel notice.
HyperSinnoh_35_11_Spear_Pillar_EventScript_Construction::
	lock
	faceplayer
	msgbox HyperSinnoh_35_11_Spear_Pillar_EventScript_Construction_Text, MSGBOX_DEFAULT
	release
	end
HyperSinnoh_35_11_Spear_Pillar_EventScript_Construction_Text:
	.string "This area is under construction.\pPlease check back later!$"

LegendsPlates_Load_Sinnoh_Spear_Pillar:
	special LegendsPlates_PrepareMap
	end
