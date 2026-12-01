ShoalCave_LowTideIceRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, LegendsPlates_Load_ShoalCave_LowTideIceRoom
	.byte 0


@ Project construction notice; no donor gameplay.
ShoalCave_LowTideIceRoom_EventScript_HyperConstruction_Canary9_1::
	lock
	faceplayer
	msgbox ShoalCave_LowTideIceRoom_EventScript_HyperConstruction_Canary9_1_Text, MSGBOX_DEFAULT
	release
	end
ShoalCave_LowTideIceRoom_EventScript_HyperConstruction_Canary9_1_Text:
	.string "This area is under construction.\p"
	.string "Please check back later!$"

LegendsPlates_Load_ShoalCave_LowTideIceRoom:
	special LegendsPlates_PrepareMap
	end
