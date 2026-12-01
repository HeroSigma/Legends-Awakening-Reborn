Sinnoh_Fuego_Ironworks_Interior_01_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, LegendsPlates_Load_Sinnoh_Fuego_Ironworks_Interior_01
	.byte 0

@ Project asset/travel notice.
HyperSinnoh_37_52_Fuego_Ironworks_EventScript_Construction::
	lock
	faceplayer
	msgbox HyperSinnoh_37_52_Fuego_Ironworks_EventScript_Construction_Text, MSGBOX_DEFAULT
	release
	end
HyperSinnoh_37_52_Fuego_Ironworks_EventScript_Construction_Text:
	.string "This area is under construction.\pPlease check back later!$"

LegendsPlates_Load_Sinnoh_Fuego_Ironworks_Interior_01:
	special LegendsPlates_PrepareMap
	end
