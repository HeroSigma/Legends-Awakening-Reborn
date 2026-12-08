#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/event_objects.h"

// Use the visible partner, including its evolution and Mega form.
void LegendsAces_PrepareInteraction(void)
{
    u16 graphicsId = gObjectEvents[gSelectedObjectEvent].graphicsId;
    if (graphicsId >= OBJ_EVENT_GFX_VARS && graphicsId <= OBJ_EVENT_GFX_VAR_F)
        graphicsId = VarGetObjectEventGraphicsId(graphicsId - OBJ_EVENT_GFX_VARS);
    enum Species species = graphicsId & OBJ_EVENT_MON_SPECIES_MASK;
    gSpecialVar_0x8004 = species;
    const u8 *line = NULL;
    switch (species)
    {
    case SPECIES_PIKACHU:
        line = COMPOUND_STRING("Pikaaaaaa!");
        break;
    case SPECIES_CHARIZARD:
        line = COMPOUND_STRING("Charrrr!");
        break;
    case SPECIES_RALTS:
        line = COMPOUND_STRING("Raaalts!");
        break;
    case SPECIES_KIRLIA:
        line = COMPOUND_STRING("Kirliaaa!");
        break;
    case SPECIES_GALLADE:
        line = COMPOUND_STRING("Gallaaade!");
        break;
    case SPECIES_FLYGON:
        line = COMPOUND_STRING("Flygooon!");
        break;
    case SPECIES_TORCHIC:
        line = COMPOUND_STRING("Torchiiic!");
        break;
    case SPECIES_COMBUSKEN:
        line = COMPOUND_STRING("Combuskeeen!");
        break;
    case SPECIES_BLAZIKEN:
        line = COMPOUND_STRING("Blaaaziken!");
        break;
    case SPECIES_MUDKIP:
        line = COMPOUND_STRING("Mudkiiip!");
        break;
    case SPECIES_MARSHTOMP:
        line = COMPOUND_STRING("Marshtooomp!");
        break;
    case SPECIES_SWAMPERT:
        line = COMPOUND_STRING("Swaaaampert!");
        break;
    case SPECIES_TREECKO:
        line = COMPOUND_STRING("Treeecko!");
        break;
    case SPECIES_GROVYLE:
        line = COMPOUND_STRING("Grooovyle!");
        break;
    case SPECIES_SCEPTILE:
        line = COMPOUND_STRING("Sceptiiile!");
        break;
    case SPECIES_SHARPEDO:
    case SPECIES_SHARPEDO_MEGA:
        line = COMPOUND_STRING("Sharpedooo!");
        break;
    case SPECIES_CAMERUPT:
    case SPECIES_CAMERUPT_MEGA:
        line = COMPOUND_STRING("Cameruuupt!");
        break;
    case SPECIES_MEWTWO:
        line = COMPOUND_STRING("Mewtwooo!");
        break;
    default:
        // Future roster partners can say their species name without a new script.
        StringCopy(gStringVar1, GetSpeciesName(species));
        StringAppend(gStringVar1, COMPOUND_STRING("!"));
        return;
    }
    StringCopy(gStringVar1, line);
}
