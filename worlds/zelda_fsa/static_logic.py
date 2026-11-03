from enum import Flag, auto
from typing import Optional, NamedTuple

class ItemType(Flag):
    none = auto()
    pegasus_boots = auto()
    pegasus_bootsL2 = auto()
    lamp = auto()
    lampL2 = auto()
    boomerang = auto()
    boomerangL2 = auto()
    bow = auto()
    bowL2 = auto()
    magic_hammer = auto()
    magic_hammerL2 = auto()
    fire_rod = auto()
    fire_rodL2 = auto()
    rocs_feather = auto()
    rocs_featherL2 = auto()
    bombs = auto()
    bombsL2 = auto()
    shovel = auto()
    shovelL2 = auto()
    slingshot = auto()
    slingshotL2 = auto()
    
    
class FormationType(Flag):
    wide = auto()
    long = auto()
    box = auto()
    cross = auto()
    solo = auto()
    none = auto()


class PlayerMode(Flag):
    any = auto()
    single = auto()
    multi = auto()


class KeyType(NamedTuple):
    name: str
    amount: int = 1


class Requirements(NamedTuple):
    items: list[list[ItemType]] = []  # conjunctive normal form
    formations: list[FormationType] = []  # conjunctive normal form
    links: int = 0
    keys: list[KeyType] = []
    gems: int = 0  # number of force gems needed
    power_bracelet: bool = False
    jewels: bool = False  # do all jewels need to be collected (configurable)
    wind_tower: bool = False  # is palace of winds access needed (configurable)
    zelda: bool = False  # is zelda required (configurable)
    special_the_mountain_path: bool = False
    special_the_swamp: bool = False
    special_temple_of_darkness: bool = False
    special_palace_of_winds: bool = False
    special_eastern_temple_multiplayer: bool = False #allows for bow or feather or bootsL2, insread of bow or bootsL2
    #options
    lamp_for_dark: bool = False
    player_mode: PlayerMode = PlayerMode.any
    # minor_tricks
    projectile_regroup: bool = False #skips needing projectiles, feather or bootsL2
    bomb_regroup: bool = False #skips needing bombs
    helmaroc_regroup: bool = False #skips needing hammer or bombs
    bowless_gohma: bool = False #skips needing bow
    jump_pound: bool = False #skips needing feather or bombs
    jump_pound_side: bool = False #skips needing boots, feather or bombs
    desert_cactus: bool = False #skips needing feather or bootsL2
    desert_death_clip: bool = False #skips needing bootsL2 or featherL2
    gap_regroup: bool = False #skips needing feather or bootsL2
    gap_big_regroup: bool = False #skips needing bootsL2 or featherL2
    gap_bigest_regroup: bool = False #skips needing bootsL2
    gap_big_bow_regroup: bool = False #skips needing bow, bootsL2 or featherL2


class LocationFlag(NamedTuple):
    roomx: int
    roomy: int
    layer: int
    index: int


class Key(NamedTuple):
    name: str
    id: int
    flagId: LocationFlag
    requirements: Requirements = Requirements()
    hard: Requirements = Requirements()
    advanced: Requirements = Requirements()
    tears: Requirements = Requirements()


class Chest(NamedTuple):
    name: str
    id: int
    flagId: LocationFlag
    requirements: Requirements = Requirements()
    hard: Requirements = Requirements()
    advanced: Requirements = Requirements()
    tears: Requirements = Requirements()


class Pedestal(NamedTuple):
    name: str
    id: int
    flagId: LocationFlag
    requirements: Requirements = Requirements()
    hard: Requirements = Requirements()
    advanced: Requirements = Requirements()
    tears: Requirements = Requirements()


class Jewel(NamedTuple):
    name: str
    id: int
    flagId: LocationFlag
    requirements: Requirements = Requirements()
    hard: Requirements = Requirements()
    advanced: Requirements = Requirements()
    tears: Requirements = Requirements()


class DoorType(Flag):
    door = auto(),
    big_chest = auto(),
    pedestal = auto(),
    moon_gate = auto(),
    local_variable = auto(),
    unknown = auto(),


class Door(NamedTuple):
    key: str
    number: int
    type: DoorType
    flagId: LocationFlag
    player_mode: PlayerMode = PlayerMode.any


class ZfsaRegion(NamedTuple):
    name: str
    stageId: int
    id: int
    requirements: Requirements = Requirements()
    keys: list[Key] = []
    chests: list[Chest] = []
    pedestals: list[Pedestal] = []
    doors: list[Door] = []
    jewel: Jewel = None
    parentRegion: Optional[str] = None

BASE_LOCATION_OFFSET = 379000

ALL_REGIONS: dict[str, ZfsaRegion] = {
    "Lake Hylia": ZfsaRegion("Lake Hylia", 10, BASE_LOCATION_OFFSET+0, Requirements([[ItemType.lamp | ItemType.fire_rod]]), [
        Key("House Key", BASE_LOCATION_OFFSET+1, LocationFlag(3,3,0,20), Requirements([[ItemType.boomerang]])),
    ], [
        Chest("River Passage Chest", BASE_LOCATION_OFFSET+2, LocationFlag(3,3,5,8), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Waterfall Climb Chest", BASE_LOCATION_OFFSET+3, LocationFlag(3,1,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Lake Cave Chest 1", BASE_LOCATION_OFFSET+4, LocationFlag(3,0,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Lake Cave Chest 2", BASE_LOCATION_OFFSET+5, LocationFlag(3,0,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Waterfall Bottom Chest 1", BASE_LOCATION_OFFSET+6, LocationFlag(3,2,6,1), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Waterfall Bottom Chest 2", BASE_LOCATION_OFFSET+7, LocationFlag(3,2,6,2), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Waterfall Bottom River Pasage Chest", BASE_LOCATION_OFFSET+8, LocationFlag(3,2,7,0), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Bridge Chest 1", BASE_LOCATION_OFFSET+9, LocationFlag(2,2,0,4), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Chest("Bridge Chest 2", BASE_LOCATION_OFFSET+10, LocationFlag(2,2,0,5), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
    ], [
        Pedestal("Broken Bridge Pedestal", BASE_LOCATION_OFFSET+11, LocationFlag(3,4,6,0), Requirements()),
        #There is a dropped item in the house, but not a pedestal
        Pedestal("Waterfall Climb Pedestal", BASE_LOCATION_OFFSET+12, LocationFlag(3,1,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
        Pedestal("Waterfall Bottom Pedestal", BASE_LOCATION_OFFSET+13, LocationFlag(3,2,7,0), Requirements([[ItemType.lamp | ItemType.fire_rod]])),
    ], [
        Door("Lake Hylia House Key", 1, DoorType.door, LocationFlag(3,3,0,11)),
    ]),
    
    "Cave of No Return": ZfsaRegion("Cave of No Return", 11, BASE_LOCATION_OFFSET+14, Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True), [
        Key("Fire Trap Room Key", BASE_LOCATION_OFFSET+15, LocationFlag(5,5,0,20), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
    ], [
        Chest("Fire Wall Room Top Left Chest", BASE_LOCATION_OFFSET+16, LocationFlag(1,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], lamp_for_dark=True)),
        Chest("Fire Wall Room Center Chest", BASE_LOCATION_OFFSET+17, LocationFlag(1,5,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], lamp_for_dark=True)),
        Chest("Large Block Push Room Top Chest", BASE_LOCATION_OFFSET+18, LocationFlag(2,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key")], lamp_for_dark=True)),
        Chest("Large Block Push Room Bottom Chest", BASE_LOCATION_OFFSET+19, LocationFlag(2,5,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key")], lamp_for_dark=True)),
        Chest("Color Block Push Room Top Chest", BASE_LOCATION_OFFSET+20, LocationFlag(3,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Color Block Push Room Bottom Chest", BASE_LOCATION_OFFSET+21, LocationFlag(3,5,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Color Block Push Room Top Right Chest", BASE_LOCATION_OFFSET+22, LocationFlag(3,5,0,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Trap Room Top Chest", BASE_LOCATION_OFFSET+23, LocationFlag(4,5,5,18), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Trap Room Bottom Chest", BASE_LOCATION_OFFSET+24, LocationFlag(4,5,5,24), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Fire Trap Room Chest", BASE_LOCATION_OFFSET+25, LocationFlag(5,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Chest("Ghost Room Chest", BASE_LOCATION_OFFSET+26, LocationFlag(4,4,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True, player_mode=PlayerMode.single)),
        Chest("Ghost Room Chest 1", BASE_LOCATION_OFFSET+27, LocationFlag(4,4,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True, player_mode=PlayerMode.multi)),
        Chest("Ghost Room Chest 2", BASE_LOCATION_OFFSET+28, LocationFlag(4,4,0,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True, player_mode=PlayerMode.multi)),
        Chest("Choice Room Chest 1", BASE_LOCATION_OFFSET+29, LocationFlag(4,2,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True)),
        Chest("Choice Room Chest 2", BASE_LOCATION_OFFSET+30, LocationFlag(4,2,5,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True)),
        Chest("Choice Room Chest 3", BASE_LOCATION_OFFSET+31, LocationFlag(4,2,5,4), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True)),
        Chest("Choice Room Chest 4", BASE_LOCATION_OFFSET+32, LocationFlag(4,2,5,5), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True)),
        Chest("Choice Room Pull Chest", BASE_LOCATION_OFFSET+33, LocationFlag(4,2,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2], [ItemType.fire_rod, ItemType.slingshot | ItemType.boomerangL2]], keys=[KeyType("Cave of No Return Progressive Key", 3)], lamp_for_dark=True)),
    ], [
        Pedestal("Entrance Pedestal 1", BASE_LOCATION_OFFSET+34, LocationFlag(1,6,0,0), Requirements()),
        Pedestal("Entrance Pedestal 2", BASE_LOCATION_OFFSET+35, LocationFlag(1,6,0,1), Requirements()),
        Pedestal("Large Block Push Room Pedestal", BASE_LOCATION_OFFSET+36, LocationFlag(2,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key")], lamp_for_dark=True)),
        Pedestal("Color Block Push Room Pedestal", BASE_LOCATION_OFFSET+37, LocationFlag(3,5,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Pedestal("Ghost Room Pedestal", BASE_LOCATION_OFFSET+38, LocationFlag(4,4,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True)),
        Pedestal("Ghost Room Pedestal 2", BASE_LOCATION_OFFSET+39, LocationFlag(4,4,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Cave of No Return Progressive Key", 2)], lamp_for_dark=True, player_mode=PlayerMode.multi)),
    ], [
        Door("Cave of No Return Progressive Key", 1, DoorType.door, LocationFlag(1,5,0,3)),
        Door("Cave of No Return Progressive Key", 2, DoorType.door, LocationFlag(2,5,0,3)),
        Door("Cave of No Return Progressive Key", 3, DoorType.door, LocationFlag(4,4,0,1), PlayerMode.single),
        Door("Cave of No Return Progressive Key", 3, DoorType.door, LocationFlag(4,4,0,0), PlayerMode.multi),
    ], parentRegion="Lake Hylia"),
    
    "Hyrule Castle": ZfsaRegion("Hyrule Castle", 13, BASE_LOCATION_OFFSET+40, Requirements([[ItemType.bombs]], keys=[KeyType("Hyrule Castle Inner Wall Key")]), [], [
        Chest("Castle Gate Upper Chest", BASE_LOCATION_OFFSET+41, LocationFlag(1,6,6,0), Requirements()),
        Chest("Castle Gate Lower Chest", BASE_LOCATION_OFFSET+42, LocationFlag(1,6,6,16), Requirements()),
        Chest("Castle Courtyard Chest 1", BASE_LOCATION_OFFSET+43, LocationFlag(1,5,0,0), Requirements()),
        Chest("Castle Courtyard Chest 2", BASE_LOCATION_OFFSET+44, LocationFlag(1,5,0,1), Requirements()),
        Chest("Castle Wall Left Chest 1", BASE_LOCATION_OFFSET+45, LocationFlag(0,4,2,4), Requirements()),
        Chest("Castle Wall Left Chest 2", BASE_LOCATION_OFFSET+46, LocationFlag(0,4,2,5), Requirements()),
        Chest("Castle Wall Right Yard Chest 1", BASE_LOCATION_OFFSET+47, LocationFlag(2,4,0,0), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]])),
        Chest("Castle Wall Right Yard Chest 2", BASE_LOCATION_OFFSET+48, LocationFlag(2,4,0,1), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]])),
        Chest("Castle Wall Right Inner Chest", BASE_LOCATION_OFFSET+49, LocationFlag(2,4,5,0), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]])),
        Chest("Throne Wall Left Chest", BASE_LOCATION_OFFSET+50, LocationFlag(1,1,0,0), Requirements([[ItemType.bombs]], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Chest("Throne Wall Right Chest", BASE_LOCATION_OFFSET+51, LocationFlag(1,1,0,1), Requirements([[ItemType.bombs]], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Chest("Throne Room Left Chest", BASE_LOCATION_OFFSET+52, LocationFlag(1,1,4,0), Requirements([[ItemType.bombs]], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Chest("Throne Room Right Chest", BASE_LOCATION_OFFSET+53, LocationFlag(1,1,4,1), Requirements([[ItemType.bombs]], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
    ], [
        Pedestal("Castle Wall Left Pedestal 1", BASE_LOCATION_OFFSET+54, LocationFlag(0,4,2,0), Requirements()),
        Pedestal("Castle Wall Left Pedestal 2", BASE_LOCATION_OFFSET+55, LocationFlag(0,4,2,1), Requirements()),
        Pedestal("Castle Wall Right Pedestal 1", BASE_LOCATION_OFFSET+56, LocationFlag(2,4,2,0), Requirements()),
        Pedestal("Castle Wall Right Pedestal 2", BASE_LOCATION_OFFSET+57, LocationFlag(2,4,2,1), Requirements()),
        Pedestal("Inner Wall Right Pedestal 1", BASE_LOCATION_OFFSET+58, LocationFlag(2,2,2,0), Requirements([], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Pedestal("Inner Wall Right Pedestal 2", BASE_LOCATION_OFFSET+59, LocationFlag(2,2,2,1), Requirements([], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Pedestal("Inner Wall Right Pedestal 3", BASE_LOCATION_OFFSET+60, LocationFlag(2,2,2,2), Requirements([], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
        Pedestal("Inner Wall Right Pedestal 4", BASE_LOCATION_OFFSET+61, LocationFlag(2,2,2,3), Requirements([], keys=[KeyType("Hyrule Castle Inner Wall Key")])),
    ], [
        Door("Hyrule Castle Inner Wall Key", 1, DoorType.door, LocationFlag(1,4,2,0)),
    ], parentRegion="Cave of No Return"),
    
    
    "The Coast": ZfsaRegion("The Coast", 20, BASE_LOCATION_OFFSET+62, Requirements([[ItemType.bombs]]), [], [
        Chest("Start Cave Chest 1", BASE_LOCATION_OFFSET+63, LocationFlag(0,1,6,0), Requirements([[ItemType.bombs]])),
        Chest("Start Cave Chest 2", BASE_LOCATION_OFFSET+64, LocationFlag(0,1,6,1), Requirements([[ItemType.bombs]])),
        Chest("Left Beach Chest", BASE_LOCATION_OFFSET+65, LocationFlag(0,2,0,0), Requirements([], projectile_regroup=True)),
        Chest("House Chest", BASE_LOCATION_OFFSET+66, LocationFlag(1,2,2,0), Requirements([[ItemType.bombs]])),
        Chest("House Cave Chest", BASE_LOCATION_OFFSET+67, LocationFlag(1,2,5,0), Requirements([[ItemType.bombs]])),
        Chest("House Beach Cave Chest", BASE_LOCATION_OFFSET+68, LocationFlag(1,2,6,1), Requirements([[ItemType.bombs]])),
        Chest("Right Beach Left Cave Chest", BASE_LOCATION_OFFSET+69, LocationFlag(2,2,5,0), Requirements([[ItemType.bombs]])),
        Chest("Right Beach Right Cave Chest", BASE_LOCATION_OFFSET+70, LocationFlag(2,2,5,1), Requirements([[ItemType.bombs]])),
        Chest("Grass Hole Chest", BASE_LOCATION_OFFSET+71, LocationFlag(6,2,7,0), Requirements([[ItemType.bombs]])),
        Chest("Grass Cave Chest", BASE_LOCATION_OFFSET+72, LocationFlag(6,2,6,0), Requirements([[ItemType.bombs]])),
        Chest("Right Battle Chest 1", BASE_LOCATION_OFFSET+73, LocationFlag(7,2,0,0), Requirements([[ItemType.bombs]])),
        Chest("Right Battle Chest 2", BASE_LOCATION_OFFSET+74, LocationFlag(7,2,0,1), Requirements([[ItemType.bombs]])),
        Chest("Right Battle Chest 3", BASE_LOCATION_OFFSET+75, LocationFlag(7,2,0,2), Requirements([[ItemType.bombs]])),
        Chest("Right Battle Chest 4", BASE_LOCATION_OFFSET+76, LocationFlag(7,2,0,3), Requirements([[ItemType.bombs]])),
        Chest("Right Ocean Chest", BASE_LOCATION_OFFSET+77, LocationFlag(8,2,0,0), Requirements([[ItemType.bombs]])),
    ], [
        Pedestal("Start Pedestal 1", BASE_LOCATION_OFFSET+78, LocationFlag(0,1,5,0), Requirements()),
        Pedestal("Start Pedestal 2", BASE_LOCATION_OFFSET+79, LocationFlag(0,1,5,1), Requirements()),
        Pedestal("Start Pedestal 3", BASE_LOCATION_OFFSET+80, LocationFlag(0,1,5,2), Requirements()),
        Pedestal("Start Pedestal 4", BASE_LOCATION_OFFSET+81, LocationFlag(0,1,5,3), Requirements()),
        Pedestal("Left Beach Pedestal 1", BASE_LOCATION_OFFSET+82, LocationFlag(0,2,5,0), Requirements()),
        Pedestal("Left Beach Pedestal 2", BASE_LOCATION_OFFSET+83, LocationFlag(0,2,5,1), Requirements()),
        Pedestal("House Beach Cave Pedestal 1", BASE_LOCATION_OFFSET+84, LocationFlag(1,2,6,0), Requirements([[ItemType.bombs]])),
        Pedestal("House Beach Cave Pedestal 2", BASE_LOCATION_OFFSET+85, LocationFlag(1,2,6,1), Requirements([[ItemType.bombs]])),
        Pedestal("River Mouth Pedestal 1", BASE_LOCATION_OFFSET+86, LocationFlag(3,2,7,0), Requirements([[ItemType.bombs]])),
        Pedestal("River Mouth Pedestal 2", BASE_LOCATION_OFFSET+87, LocationFlag(3,2,7,1), Requirements([[ItemType.bombs]])),
        Pedestal("Maze Left Hole Pedestal", BASE_LOCATION_OFFSET+88, LocationFlag(5,2,5,0), Requirements([[ItemType.bombs]])),
    ], []),
    
    "Village of the Blue Maiden": ZfsaRegion("Village of the Blue Maiden", 21, BASE_LOCATION_OFFSET+89, Requirements([[ItemType.pegasus_boots | ItemType.rocs_feather | ItemType.bombs]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Book")]), [
        Key("Village East Forrest Pearl", BASE_LOCATION_OFFSET+90, LocationFlag(2,2,5,74), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        #2 pearls, the letter and the book are given by npcs, make those checks instead?
    ], [
        Chest("Intersection Chest 1", BASE_LOCATION_OFFSET+91, LocationFlag(1,2,0,4), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Chest("Intersection Chest 2", BASE_LOCATION_OFFSET+92, LocationFlag(1,2,0,5), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Chest("Village East Chest", BASE_LOCATION_OFFSET+93, LocationFlag(2,2,1,17), Requirements([[ItemType.shovel, ItemType.bombs]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Chest("Village North Chest 1", BASE_LOCATION_OFFSET+94, LocationFlag(1,1,3,4), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village North Moon Gate")])),
        Chest("Village North Chest 2", BASE_LOCATION_OFFSET+95, LocationFlag(1,1,3,12), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village North Moon Gate")])),
        Chest("Village West Right House Chest", BASE_LOCATION_OFFSET+96, LocationFlag(0,1,2,0), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Chest("Village West Left Dark House Chest", BASE_LOCATION_OFFSET+97, LocationFlag(0,1,3,0), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village West Moon Gate")])),
    ], [
        Pedestal("Village East Barn Pedestal 1", BASE_LOCATION_OFFSET+98, LocationFlag(2,2,2,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East Barn Pedestal 2", BASE_LOCATION_OFFSET+99, LocationFlag(2,2,2,1), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East Right House Pedestal 1", BASE_LOCATION_OFFSET+100, LocationFlag(2,2,2,2), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East Right House Pedestal 2", BASE_LOCATION_OFFSET+101, LocationFlag(2,2,2,3), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East Right House Pedestal 3", BASE_LOCATION_OFFSET+102, LocationFlag(2,2,2,4), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East Right House Pedestal 4", BASE_LOCATION_OFFSET+103, LocationFlag(2,2,2,5), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")])),
        Pedestal("Village East RNG Pedestal 1-1", BASE_LOCATION_OFFSET+104, LocationFlag(2,2,3,0), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 1-2", BASE_LOCATION_OFFSET+105, LocationFlag(2,2,3,1), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 2-1", BASE_LOCATION_OFFSET+106, LocationFlag(2,2,3,2), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 2-2", BASE_LOCATION_OFFSET+107, LocationFlag(2,2,3,3), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 3-1", BASE_LOCATION_OFFSET+108, LocationFlag(2,2,3,4), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 3-2", BASE_LOCATION_OFFSET+109, LocationFlag(2,2,3,5), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 4-1", BASE_LOCATION_OFFSET+110, LocationFlag(2,2,3,6), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        Pedestal("Village East RNG Pedestal 4-2", BASE_LOCATION_OFFSET+111, LocationFlag(2,2,3,7), Requirements([[ItemType.shovel]], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village East Moon Gate")])),
        #There is a npc that gives an item in the West Left House, but not a pedestal
        Pedestal("Village West Right Dark House Pedestal 1", BASE_LOCATION_OFFSET+112, LocationFlag(0,1,3,0), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village West Moon Gate")])),
        Pedestal("Village West Right Dark House Pedestal 2", BASE_LOCATION_OFFSET+113, LocationFlag(0,1,3,1), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village West Moon Gate")])),
        Pedestal("Village West Right Dark House Pedestal 3", BASE_LOCATION_OFFSET+114, LocationFlag(0,1,3,2), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate"), KeyType("Village of the Blue Maiden Village West Moon Gate")])),
        #There is a npc that gives an item in the North Missing House, requires letter, but not a pedestal, and can become unobtainable if you have the book
        Pedestal("Village North Long House Pedestal", BASE_LOCATION_OFFSET+115, LocationFlag(1,1,2,0), Requirements([], keys=[KeyType("Village of the Blue Maiden Village Entrance Moon Gate")], gap_regroup=True)),
    ], [
        Door("Village of the Blue Maiden Village Entrance Moon Gate", 1, DoorType.moon_gate, LocationFlag(1,2,0,16)),
        Door("Village of the Blue Maiden Village East Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,2,0,14)),
        Door("Village of the Blue Maiden Village North Moon Gate", 1, DoorType.moon_gate, LocationFlag(1,1,0,4)),
        Door("Village of the Blue Maiden Village West Moon Gate", 1, DoorType.moon_gate, LocationFlag(0,1,0,40)),
        Door("Village of the Blue Maiden Book", 1, DoorType.local_variable, LocationFlag(1,1,0,16)),
        Door("Village of the Blue Maiden Letter", 1, DoorType.unknown, LocationFlag(1,1,0,0)), #only grants you a roc's feather
    ], parentRegion="The Coast"),
    
    "Eastern Temple": ZfsaRegion("Eastern Temple", 23, BASE_LOCATION_OFFSET+116, Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.boomerang]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True), [
        Key("North East Room Pearl", BASE_LOCATION_OFFSET+117, LocationFlag(3,4,0,24), Requirements([], keys=[KeyType("Eastern Temple Entrance Key")])),
        Key("North West Room Pearl", BASE_LOCATION_OFFSET+118, LocationFlag(1,4,0,5), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")])),
    ], [
        Chest("Entrance Chest 1", BASE_LOCATION_OFFSET+119, LocationFlag(2,8,0,1), Requirements()),
        Chest("Entrance Chest 2", BASE_LOCATION_OFFSET+120, LocationFlag(2,8,0,2), Requirements()),
        Chest("East Room Right Chest", BASE_LOCATION_OFFSET+121, LocationFlag(4,5,5,19), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("East Room Top Chest 1", BASE_LOCATION_OFFSET+122, LocationFlag(4,5,6,1), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("East Room Top Chest 2", BASE_LOCATION_OFFSET+123, LocationFlag(4,5,6,2), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("East Room Bottom Chest 1", BASE_LOCATION_OFFSET+124, LocationFlag(4,5,7,1), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("East Room Bottom Chest 2", BASE_LOCATION_OFFSET+125, LocationFlag(4,5,7,5), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("East Room Bottom Chest 3", BASE_LOCATION_OFFSET+126, LocationFlag(4,5,7,6), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("South East Room Chest", BASE_LOCATION_OFFSET+127, LocationFlag(3,6,2,6), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South East Key")])),
        Chest("South Room Chest 1", BASE_LOCATION_OFFSET+128, LocationFlag(2,6,6,4), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South East Key")])),
        Chest("South Room Chest 2", BASE_LOCATION_OFFSET+129, LocationFlag(2,6,5,33), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South East Key")])),
        Chest("West Room Chest 1", BASE_LOCATION_OFFSET+130, LocationFlag(0,5,0,0), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("West Room Chest 2", BASE_LOCATION_OFFSET+131, LocationFlag(0,5,0,1), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("West Room Lower Chest 1", BASE_LOCATION_OFFSET+132, LocationFlag(0,5,2,0), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("West Room Lower Chest 2", BASE_LOCATION_OFFSET+133, LocationFlag(0,5,2,2), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Chest("South West Room Chest", BASE_LOCATION_OFFSET+134, LocationFlag(1,6,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South West Key")])),
        Chest("North Room Chest 1", BASE_LOCATION_OFFSET+135, LocationFlag(2,4,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")], player_mode=PlayerMode.single)),
        Chest("North Room Chest 2", BASE_LOCATION_OFFSET+136, LocationFlag(2,4,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")], player_mode=PlayerMode.single)),
        Chest("North Room Chest", BASE_LOCATION_OFFSET+137, LocationFlag(2,4,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")], player_mode=PlayerMode.multi)),
        Chest("Battle Room Right Chest", BASE_LOCATION_OFFSET+138, LocationFlag(2,3,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True)),
        Chest("Battle Room Left Chest", BASE_LOCATION_OFFSET+139, LocationFlag(2,3,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bow | ItemType.pegasus_bootsL2]], keys=[KeyType("Eastern Temple Entrance Key")], player_mode=PlayerMode.single)),
        #Chest("Big Chest", BASE_LOCATION_OFFSET+140, LocationFlag(2,2,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple Big Key")], special_eastern_temple_multiplayer=True)),
    ], [
        Pedestal("Center Room Pedestal", BASE_LOCATION_OFFSET+141, LocationFlag(2,5,0,0), Requirements([], keys=[KeyType("Eastern Temple Entrance Key")])),
        Pedestal("North East Room Pedestal 1", BASE_LOCATION_OFFSET+142, LocationFlag(3,4,0,0), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple North East Moon Gate")])),
        Pedestal("North East Room Pedestal 2", BASE_LOCATION_OFFSET+143, LocationFlag(3,4,0,1), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple North East Moon Gate")])),
        Pedestal("North East Room Pedestal 3", BASE_LOCATION_OFFSET+144, LocationFlag(3,4,0,2), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple North East Moon Gate")])),
        Pedestal("North East Room Pedestal 4", BASE_LOCATION_OFFSET+145, LocationFlag(3,4,0,3), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple North East Moon Gate")])),
        Pedestal("East Room Pedestal", BASE_LOCATION_OFFSET+146, LocationFlag(4,5,5,0), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key")])),
        Pedestal("South Room Left Pedestal", BASE_LOCATION_OFFSET+147, LocationFlag(2,6,4,0), Requirements([], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South West Key")])),
        Pedestal("South Room Right Pedestal", BASE_LOCATION_OFFSET+148, LocationFlag(2,6,5,0), Requirements([[ItemType.bombs]], keys=[KeyType("Eastern Temple Entrance Key"), KeyType("Eastern Temple South East Key")])),
        Pedestal("Boss Room Pedestal 1", BASE_LOCATION_OFFSET+149, LocationFlag(2,1,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True)),
        Pedestal("Boss Room Pedestal 2", BASE_LOCATION_OFFSET+150, LocationFlag(2,1,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True)),
        Pedestal("Boss Room Pedestal 3", BASE_LOCATION_OFFSET+151, LocationFlag(2,1,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True)),
        Pedestal("Boss Room Pedestal 4", BASE_LOCATION_OFFSET+152, LocationFlag(2,1,5,3), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Eastern Temple Entrance Key")], special_eastern_temple_multiplayer=True)),
    ], [
        Door("Eastern Temple Entrance Key", 1, DoorType.door, LocationFlag(2,8,0,0)),
        Door("Eastern Temple North East Moon Gate", 1, DoorType.moon_gate, LocationFlag(3,4,0,29)),
        Door("Eastern Temple South East Key", 1, DoorType.door, LocationFlag(3,5,0,0)),
        Door("Eastern Temple South West Key", 1, DoorType.door, LocationFlag(1,5,0,0)),
        Door("Eastern Temple South West Moon Gate", 1, DoorType.moon_gate, LocationFlag(1,6,0,25)),
        #Door("Eastern Temple Big Key", 1, DoorType.big_chest, LocationFlag(2,2,0,0)),
    ], parentRegion="Village of the Blue Maiden"),
    
    
    "Death Mountain Foothills": ZfsaRegion("Death Mountain Foothills", 30, BASE_LOCATION_OFFSET+153, Requirements([[ItemType.magic_hammer]], gap_big_bow_regroup=True), [], [
        Chest("Start Chest", BASE_LOCATION_OFFSET+154, LocationFlag(0,8,5,2), Requirements()),
        Chest("Past Bridge Chest 1", BASE_LOCATION_OFFSET+155, LocationFlag(0,5,5,42), Requirements([], gap_big_bow_regroup=True, player_mode=PlayerMode.single)),
        Chest("Past Bridge Chest 2", BASE_LOCATION_OFFSET+156, LocationFlag(0,5,5,43), Requirements([], gap_big_bow_regroup=True, player_mode=PlayerMode.single)),
        Chest("Past Bridge Chest 1", BASE_LOCATION_OFFSET+157, LocationFlag(0,5,5,34), Requirements([], gap_big_bow_regroup=True, player_mode=PlayerMode.multi)),
        Chest("Past Bridge Chest 2", BASE_LOCATION_OFFSET+158, LocationFlag(0,5,5,35), Requirements([], gap_big_bow_regroup=True, player_mode=PlayerMode.multi)),
        Chest("Mountain Side Chest 1", BASE_LOCATION_OFFSET+159, LocationFlag(0,4,5,0), Requirements([], gap_big_bow_regroup=True)),
        Chest("Mountain Side Chest 2", BASE_LOCATION_OFFSET+160, LocationFlag(0,4,5,1), Requirements([], gap_big_bow_regroup=True)),
        Chest("Maze Chest", BASE_LOCATION_OFFSET+161, LocationFlag(1,4,5,2), Requirements([[ItemType.magic_hammer]], gap_big_bow_regroup=True)),
        Chest("Mountain Side Bomb Chest", BASE_LOCATION_OFFSET+162, LocationFlag(1,3,5,0), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.boomerang | ItemType.bow | ItemType.fire_rod | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.magic_hammerL2]], gap_big_bow_regroup=True)),
        Chest("Mountain Path Lower Chest", BASE_LOCATION_OFFSET+163, LocationFlag(2,3,5,1), Requirements([[ItemType.magic_hammer, ItemType.boomerang | ItemType.rocs_feather | ItemType.pegasus_bootsL2 | ItemType.bombsL2 | ItemType.slingshotL2]], gap_big_bow_regroup=True)),
        Chest("Hebra's Hill Chest 1", BASE_LOCATION_OFFSET+164, LocationFlag(2,1,5,0), Requirements([[ItemType.magic_hammer]], gap_big_bow_regroup=True)),
        Chest("Hebra's Hill Chest 2", BASE_LOCATION_OFFSET+165, LocationFlag(2,1,5,1), Requirements([[ItemType.magic_hammer]], gap_big_bow_regroup=True)),
    ], [
        Pedestal("Left Storage Pedestal 1", BASE_LOCATION_OFFSET+166, LocationFlag(0,7,2,0), Requirements()),
        Pedestal("Left Storage Pedestal 2", BASE_LOCATION_OFFSET+167, LocationFlag(0,7,2,1), Requirements()),
        Pedestal("Left Storage Pedestal 3", BASE_LOCATION_OFFSET+168, LocationFlag(0,7,2,2), Requirements()),
        Pedestal("Left Storage Pedestal 4", BASE_LOCATION_OFFSET+169, LocationFlag(0,7,2,3), Requirements()),
        Pedestal("Right Storage Pedestal 1", BASE_LOCATION_OFFSET+170, LocationFlag(0,7,3,0), Requirements()),
        Pedestal("Right Storage Pedestal 2", BASE_LOCATION_OFFSET+171, LocationFlag(0,7,3,1), Requirements()),
        Pedestal("Right Storage Pedestal 3", BASE_LOCATION_OFFSET+172, LocationFlag(0,7,3,2), Requirements()),
        Pedestal("Right Storage Pedestal 4", BASE_LOCATION_OFFSET+173, LocationFlag(0,7,3,3), Requirements()),
        Pedestal("Past Bridge Pedestal", BASE_LOCATION_OFFSET+174, LocationFlag(0,5,5,0), Requirements()),
        Pedestal("Moveable House Pedestal 1", BASE_LOCATION_OFFSET+175, LocationFlag(2,4,0,0), Requirements([], gap_big_bow_regroup=True)),
        Pedestal("Moveable House Pedestal 2", BASE_LOCATION_OFFSET+176, LocationFlag(2,4,0,1), Requirements([], gap_big_bow_regroup=True)),
        Pedestal("Moveable House Pedestal 3", BASE_LOCATION_OFFSET+177, LocationFlag(2,4,0,2), Requirements([], gap_big_bow_regroup=True)),
        Pedestal("Moveable House Pedestal 4", BASE_LOCATION_OFFSET+178, LocationFlag(2,4,0,3), Requirements([], gap_big_bow_regroup=True)),
        Pedestal("Mountain Side Bomb Pedestal", BASE_LOCATION_OFFSET+179, LocationFlag(1,3,5,0), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.boomerang | ItemType.bow | ItemType.fire_rod | ItemType.bombs | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.magic_hammerL2]], gap_big_bow_regroup=True)),
    ], []),
    
    "The Mountain Path": ZfsaRegion("The Mountain Path", 31, BASE_LOCATION_OFFSET+180, Requirements([], helmaroc_regroup=True), [
        Key("Water Storage Key", BASE_LOCATION_OFFSET+181, LocationFlag(3,4,0,41), Requirements([[ItemType.magic_hammer]])),#This is a Hammer Bulge
    ], [
        Chest("Platform Wall Center Chest", BASE_LOCATION_OFFSET+182, LocationFlag(0,6,6,0), Requirements()),
        Chest("Platform Wall Right Chest 1", BASE_LOCATION_OFFSET+183, LocationFlag(0,6,7,0), Requirements([], bomb_regroup=True)),
        Chest("Platform Wall Right Chest 2", BASE_LOCATION_OFFSET+184, LocationFlag(0,6,7,1), Requirements([], bomb_regroup=True)),
        Chest("House Chest", BASE_LOCATION_OFFSET+185, LocationFlag(2,4,6,0), Requirements([], special_the_mountain_path=True)),
    ], [
        Pedestal("Start Left Cave Upper Pedestal 1", BASE_LOCATION_OFFSET+186, LocationFlag(0,7,6,0), Requirements()),
        Pedestal("Start Left Cave Upper Pedestal 2", BASE_LOCATION_OFFSET+187, LocationFlag(0,7,6,1), Requirements()),
        Pedestal("Start Left Cave Lower Pedestal 1", BASE_LOCATION_OFFSET+188, LocationFlag(0,7,6,2), Requirements()),
        Pedestal("Start Left Cave Lower Pedestal 2", BASE_LOCATION_OFFSET+189, LocationFlag(0,7,6,3), Requirements()),
        Pedestal("Start Left Cave Lower Pedestal 3", BASE_LOCATION_OFFSET+190, LocationFlag(0,7,6,4), Requirements()),
        Pedestal("Start Left Cave Lower Pedestal 4", BASE_LOCATION_OFFSET+191, LocationFlag(0,7,6,5), Requirements()),
        Pedestal("Platform Wall Center Pedestal 1", BASE_LOCATION_OFFSET+192, LocationFlag(0,6,6,0), Requirements()),
        Pedestal("Platform Wall Center Pedestal 2", BASE_LOCATION_OFFSET+193, LocationFlag(0,6,6,1), Requirements()),
        Pedestal("Platform Wall Center Pedestal 3", BASE_LOCATION_OFFSET+194, LocationFlag(0,6,6,2), Requirements()),
        Pedestal("Big Bombs Pedestal 1", BASE_LOCATION_OFFSET+195, LocationFlag(0,5,7,0), Requirements()),
        Pedestal("Big Bombs Pedestal 2", BASE_LOCATION_OFFSET+196, LocationFlag(0,5,7,1), Requirements()),
        Pedestal("House Pedestal 1", BASE_LOCATION_OFFSET+197, LocationFlag(2,4,2,0), Requirements()),
        Pedestal("House Pedestal 2", BASE_LOCATION_OFFSET+198, LocationFlag(2,4,2,1), Requirements()),
        Pedestal("Water Storage Pedestal 1", BASE_LOCATION_OFFSET+199, LocationFlag(3,4,7,0), Requirements([], keys=[KeyType("The Mountain Path Water Storage Key")])),
        Pedestal("Water Storage Pedestal 2", BASE_LOCATION_OFFSET+200, LocationFlag(3,4,7,1), Requirements([], keys=[KeyType("The Mountain Path Water Storage Key")])),
        Pedestal("Battle Left House Pedestal 1", BASE_LOCATION_OFFSET+201, LocationFlag(3,2,3,0), Requirements()),
        Pedestal("Battle Left House Pedestal 2", BASE_LOCATION_OFFSET+202, LocationFlag(3,2,3,1), Requirements()),
        Pedestal("Battle Left House Pedestal 3", BASE_LOCATION_OFFSET+203, LocationFlag(3,2,3,2), Requirements()),
        Pedestal("Battle Left House Pedestal 4", BASE_LOCATION_OFFSET+204, LocationFlag(3,2,3,3), Requirements()),
        Pedestal("Battle Right House Pedestal 1", BASE_LOCATION_OFFSET+205, LocationFlag(3,2,2,0), Requirements()),
        Pedestal("Battle Right House Pedestal 2", BASE_LOCATION_OFFSET+206, LocationFlag(3,2,2,1), Requirements()),
        Pedestal("Battle Right House Pedestal 3", BASE_LOCATION_OFFSET+207, LocationFlag(3,2,2,2), Requirements()),
        Pedestal("Battle Right House Pedestal 4", BASE_LOCATION_OFFSET+208, LocationFlag(3,2,2,3), Requirements()),
        Pedestal("Boss Battle Left Pedestal", BASE_LOCATION_OFFSET+209, LocationFlag(5,0,5,0), Requirements()),
        Pedestal("Boss Battle Right Pedestal", BASE_LOCATION_OFFSET+210, LocationFlag(5,0,6,0), Requirements()),
    ], [
        Door("The Mountain Path Water Storage Key", 1, DoorType.door, LocationFlag(3,4,7,0)),
    ], parentRegion="Death Mountain Foothills"),
    
    "Tower of Flames": ZfsaRegion("Tower of Flames", 33, BASE_LOCATION_OFFSET+211, Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2, ItemType.bombs]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True), [], [
        Chest("2F Chest", BASE_LOCATION_OFFSET+212, LocationFlag(1,7,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Chest("2F Chest 2", BASE_LOCATION_OFFSET+213, LocationFlag(1,7,0,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], player_mode=PlayerMode.multi)),
        Chest("2F Chest 3", BASE_LOCATION_OFFSET+214, LocationFlag(1,7,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], player_mode=PlayerMode.multi)),
        Chest("3F Chest 1", BASE_LOCATION_OFFSET+215, LocationFlag(1,6,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], gap_regroup=True)),
        Chest("3F Chest 2", BASE_LOCATION_OFFSET+216, LocationFlag(1,6,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], gap_regroup=True)),
        Chest("4F Chest 1", BASE_LOCATION_OFFSET+217, LocationFlag(1,5,6,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], gap_regroup=True)),
        Chest("4F Chest 2", BASE_LOCATION_OFFSET+218, LocationFlag(1,5,5,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], gap_regroup=True)),
        Chest("4F Chest 3", BASE_LOCATION_OFFSET+219, LocationFlag(1,5,5,3), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], gap_regroup=True)),
        Chest("6F Chest 1", BASE_LOCATION_OFFSET+220, LocationFlag(1,3,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Chest("6F Chest 2", BASE_LOCATION_OFFSET+221, LocationFlag(1,3,0,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Chest("6F Chest 3", BASE_LOCATION_OFFSET+222, LocationFlag(1,3,6,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2, ItemType.bombs]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Chest("7F Chest 1", BASE_LOCATION_OFFSET+223, LocationFlag(0,2,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Chest("7F Chest 2", BASE_LOCATION_OFFSET+224, LocationFlag(0,2,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
    ], [
        Pedestal("Entrance Pedestal 1", BASE_LOCATION_OFFSET+225, LocationFlag(0,9,0,0), Requirements()),
        Pedestal("Entrance Pedestal 2", BASE_LOCATION_OFFSET+226, LocationFlag(0,9,0,1), Requirements()),
        Pedestal("2F Pedestal 1", BASE_LOCATION_OFFSET+227, LocationFlag(0,7,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("2F Pedestal 2", BASE_LOCATION_OFFSET+228, LocationFlag(0,7,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("3F Pedestal 1", BASE_LOCATION_OFFSET+229, LocationFlag(0,6,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("3F Pedestal 2", BASE_LOCATION_OFFSET+230, LocationFlag(0,6,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("3F Pedestal 3", BASE_LOCATION_OFFSET+231, LocationFlag(0,6,0,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("3F Pedestal 4", BASE_LOCATION_OFFSET+232, LocationFlag(0,6,0,3), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]])),
        Pedestal("5F Pedestal", BASE_LOCATION_OFFSET+233, LocationFlag(0,4,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("6F Pedestal 1", BASE_LOCATION_OFFSET+234, LocationFlag(1,3,5,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("6F Pedestal 2", BASE_LOCATION_OFFSET+235, LocationFlag(1,3,5,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("6F Pedestal 3", BASE_LOCATION_OFFSET+236, LocationFlag(1,3,5,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("6F Pedestal 4", BASE_LOCATION_OFFSET+237, LocationFlag(1,3,5,3), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("7F Pedestal 1", BASE_LOCATION_OFFSET+238, LocationFlag(0,2,0,0), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("7F Pedestal 2", BASE_LOCATION_OFFSET+239, LocationFlag(0,2,0,1), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("7F Pedestal 3", BASE_LOCATION_OFFSET+240, LocationFlag(0,2,0,2), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
        Pedestal("7F Pedestal 4", BASE_LOCATION_OFFSET+241, LocationFlag(0,2,0,3), Requirements([[ItemType.bow | ItemType.slingshot | ItemType.pegasus_bootsL2 | ItemType.boomerangL2 | ItemType.bombsL2]], keys=[KeyType("Tower of Flames 4F Key")], gap_regroup=True)),
    ], [
        Door("Tower of Flames 4F Key", 1, DoorType.door, LocationFlag(1,5,0,0)),
    ], parentRegion="The Mountain Path"),
    
    
    "The Field": ZfsaRegion("The Field", 40, BASE_LOCATION_OFFSET+242, Requirements([[ItemType.shovel]]), [
        #The son in someone's house gives Storage key
        Key("Strange Cave Key", BASE_LOCATION_OFFSET+243, LocationFlag(6,0,3,11), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
    ], [
        Chest("Lon Lon Ranch Hole Chest 1", BASE_LOCATION_OFFSET+244, LocationFlag(2,8,6,0), Requirements()),
        Chest("Lon Lon Ranch Hole Chest 2", BASE_LOCATION_OFFSET+245, LocationFlag(2,8,6,1), Requirements()),
        Chest("Lon Lon Ranch Basement Chest 1", BASE_LOCATION_OFFSET+246, LocationFlag(2,8,5,2), Requirements()),
        Chest("Lon Lon Ranch Basement Chest 2", BASE_LOCATION_OFFSET+247, LocationFlag(2,8,5,5), Requirements()),
        Chest("House Right Hole Chest", BASE_LOCATION_OFFSET+248, LocationFlag(6,3,5,0), Requirements()),
        Chest("House Left Hole Chest", BASE_LOCATION_OFFSET+249, LocationFlag(6,3,6,0), Requirements()),
        Chest("House Yard Chest", BASE_LOCATION_OFFSET+250, LocationFlag(6,3,0,0), Requirements()),
        Chest("House North Left Hole Chest", BASE_LOCATION_OFFSET+251, LocationFlag(6,2,5,0), Requirements()),
        Chest("House North Right Hole Chest", BASE_LOCATION_OFFSET+252, LocationFlag(6,2,5,3), Requirements()),
        Chest("Fairy Cave Chest", BASE_LOCATION_OFFSET+253, LocationFlag(7,1,5,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Chest("Fairy Gap Chest", BASE_LOCATION_OFFSET+254, LocationFlag(7,1,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Chest("Storage North North Hole Chest", BASE_LOCATION_OFFSET+255, LocationFlag(7,2,5,0), Requirements([[ItemType.shovel]])),
        Chest("Storage North West Hole Chest", BASE_LOCATION_OFFSET+256, LocationFlag(7,2,5,1), Requirements([[ItemType.shovel]])),
        Chest("Storage North East Hole Chest", BASE_LOCATION_OFFSET+257, LocationFlag(7,2,5,2), Requirements([[ItemType.shovel]])),
        Chest("Storage North South Hole Chest", BASE_LOCATION_OFFSET+258, LocationFlag(7,2,6,3), Requirements([[ItemType.shovel]])),
        Chest("Movable House Hole Chest 1", BASE_LOCATION_OFFSET+259, LocationFlag(8,1,5,0), Requirements([[ItemType.shovel]])),
        Chest("Movable House Hole Chest 2", BASE_LOCATION_OFFSET+260, LocationFlag(8,1,5,1), Requirements([[ItemType.shovel]])),
    ], [
        Pedestal("Lon Lon Ranch Basement Pedestal 1", BASE_LOCATION_OFFSET+261, LocationFlag(2,8,5,0), Requirements()),
        Pedestal("Lon Lon Ranch Basement Pedestal 2", BASE_LOCATION_OFFSET+262, LocationFlag(2,8,5,1), Requirements()),
        Pedestal("Lon Lon Ranch Basement Pedestal 3", BASE_LOCATION_OFFSET+263, LocationFlag(2,8,5,2), Requirements()),
        Pedestal("Lon Lon Ranch Basement Pedestal 4", BASE_LOCATION_OFFSET+264, LocationFlag(2,8,5,3), Requirements()),
        Pedestal("Storage Pedestal 1", BASE_LOCATION_OFFSET+265, LocationFlag(7,3,2,0), Requirements([], keys=[KeyType("The Field Storage Key")])),
        Pedestal("Storage Pedestal 2", BASE_LOCATION_OFFSET+266, LocationFlag(7,3,2,1), Requirements([], keys=[KeyType("The Field Storage Key")])),
        Pedestal("Storage Pedestal 3", BASE_LOCATION_OFFSET+267, LocationFlag(7,3,2,2), Requirements([], keys=[KeyType("The Field Storage Key")])),
        Pedestal("Storage Pedestal 4", BASE_LOCATION_OFFSET+268, LocationFlag(7,3,2,3), Requirements([], keys=[KeyType("The Field Storage Key")])),
        Pedestal("Strange Cave Pedestal", BASE_LOCATION_OFFSET+269, LocationFlag(6,0,5,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("The Field Stange Cave Key")])),
        Pedestal("Movable House Pedestal 1", BASE_LOCATION_OFFSET+270, LocationFlag(8,1,2,0), Requirements([[ItemType.shovel]])),
        Pedestal("Movable House Pedestal 2", BASE_LOCATION_OFFSET+271, LocationFlag(8,1,2,1), Requirements([[ItemType.shovel]])),
        Pedestal("Movable House Pedestal 3", BASE_LOCATION_OFFSET+272, LocationFlag(8,1,2,2), Requirements([[ItemType.shovel]])),
        Pedestal("Movable House Pedestal 4", BASE_LOCATION_OFFSET+273, LocationFlag(8,1,2,3), Requirements([[ItemType.shovel]])),
    ], [
        Door("The Field Storage Key", 1, DoorType.door, LocationFlag(7,3,0,0)),
        Door("The Field Stange Cave Key", 1, DoorType.door, LocationFlag(6,0,5,0)),
    ], jewel=Jewel("Blue Royal Jewel", BASE_LOCATION_OFFSET+274, LocationFlag(8,0,0,18), Requirements([[ItemType.shovel]])),
    ),
    
    "The Swamp": ZfsaRegion("The Swamp", 41, BASE_LOCATION_OFFSET+275, Requirements([[ItemType.rocs_feather]], power_bracelet=True), [
        Key("Graveyard East Key", BASE_LOCATION_OFFSET+276, LocationFlag(1,5,6,62), Requirements([[ItemType.rocs_feather, ItemType.bow]], keys=[KeyType("The Swamp Progressive Graveyard East Key")])),
    ], [
        Chest("East Cave Chest", BASE_LOCATION_OFFSET+277, LocationFlag(4,8,5,1), Requirements()),
        Chest("East Lily Pad Chest 1", BASE_LOCATION_OFFSET+278, LocationFlag(3,8,5,6), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound=True)),
        Chest("East Lily Pad Chest 2", BASE_LOCATION_OFFSET+279, LocationFlag(3,8,5,16), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound=True)),
        Chest("Graveyard Entrance South Cave Chest 1", BASE_LOCATION_OFFSET+280, LocationFlag(0,6,5,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound=True)),
        Chest("Graveyard Entrance South Cave Chest 2", BASE_LOCATION_OFFSET+281, LocationFlag(0,6,5,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound=True)),
        Chest("Graveyard Entrance North Cave Chest", BASE_LOCATION_OFFSET+282, LocationFlag(0,6,7,8), Requirements([[ItemType.rocs_feather]])),
        Chest("Graveyard West Grave Chest 1", BASE_LOCATION_OFFSET+283, LocationFlag(0,5,5,0), Requirements([[ItemType.rocs_feather]])),
        Chest("Graveyard West Grave Chest 2", BASE_LOCATION_OFFSET+284, LocationFlag(0,5,5,1), Requirements([[ItemType.rocs_feather]])),
        Chest("Dampe Chest", BASE_LOCATION_OFFSET+285, LocationFlag(0,4,2,0), Requirements([[ItemType.rocs_feather]], special_the_swamp=True)),
        Chest("Graveyard East Chest 1", BASE_LOCATION_OFFSET+286, LocationFlag(1,5,7,16), Requirements([[ItemType.rocs_feather, ItemType.bow]])),
        Chest("Graveyard East Chest 2", BASE_LOCATION_OFFSET+287, LocationFlag(1,5,7,18), Requirements([[ItemType.rocs_feather, ItemType.bow]], keys=[KeyType("The Swamp Progressive Graveyard East Key", 2)])),
        Chest("Graveyard East Chest 3", BASE_LOCATION_OFFSET+288, LocationFlag(1,5,7,21), Requirements([[ItemType.rocs_feather, ItemType.bow]], keys=[KeyType("The Swamp Progressive Graveyard East Key", 2)])),
        Chest("Graveyard East Chest 4", BASE_LOCATION_OFFSET+289, LocationFlag(1,5,6,2), Requirements([[ItemType.rocs_feather, ItemType.bow]], keys=[KeyType("The Swamp Progressive Graveyard East Key", 2)])),
    ], [
        Pedestal("East Cave Pedestal 1", BASE_LOCATION_OFFSET+290, LocationFlag(4,8,7,0), Requirements()),
        Pedestal("East Cave Pedestal 2", BASE_LOCATION_OFFSET+291, LocationFlag(4,8,7,1), Requirements()),
        Pedestal("East Cave Pedestal 3", BASE_LOCATION_OFFSET+292, LocationFlag(4,8,7,2), Requirements()),
        Pedestal("East Cave Pedestal 4", BASE_LOCATION_OFFSET+293, LocationFlag(4,8,7,3), Requirements()),
        Pedestal("East Lily Pad Pedestal 1", BASE_LOCATION_OFFSET+294, LocationFlag(3,8,7,0), Requirements()),
        Pedestal("East Lily Pad Pedestal 2", BASE_LOCATION_OFFSET+295, LocationFlag(3,8,7,1), Requirements()),
        Pedestal("East Lily Pad Pedestal 3", BASE_LOCATION_OFFSET+296, LocationFlag(3,8,7,2), Requirements()),
        Pedestal("East Lily Pad Pedestal 4", BASE_LOCATION_OFFSET+297, LocationFlag(3,8,7,3), Requirements()),
        Pedestal("Graveyard West Pedestal", BASE_LOCATION_OFFSET+298, LocationFlag(0,5,3,0), Requirements([[ItemType.rocs_feather]])),
        Pedestal("Graveyard Exit Pedestal 1", BASE_LOCATION_OFFSET+299, LocationFlag(1,4,0,0), Requirements([[ItemType.rocs_feather]], power_bracelet=True)),
        Pedestal("Graveyard Exit Pedestal 2", BASE_LOCATION_OFFSET+300, LocationFlag(1,4,0,1), Requirements([[ItemType.rocs_feather]], power_bracelet=True)),
        Pedestal("Graveyard Exit Pedestal 3", BASE_LOCATION_OFFSET+301, LocationFlag(1,4,0,2), Requirements([[ItemType.rocs_feather]], power_bracelet=True)),
        Pedestal("Graveyard Exit Pedestal 4", BASE_LOCATION_OFFSET+302, LocationFlag(1,4,0,3), Requirements([[ItemType.rocs_feather]], power_bracelet=True)),
    ], [
        Door("The Swamp Moon Gate", 1, DoorType.moon_gate, LocationFlag(0,4,0,83)),
        Door("The Swamp Progressive Graveyard East Key", 1, DoorType.door, LocationFlag(1,5,6,14), PlayerMode.single),
        Door("The Swamp Progressive Graveyard East Key", 1, DoorType.door, LocationFlag(1,5,6,4), PlayerMode.multi),
        Door("The Swamp Progressive Graveyard East Key", 2, DoorType.door, LocationFlag(1,5,6,33), PlayerMode.single),
        Door("The Swamp Progressive Graveyard East Key", 2, DoorType.door, LocationFlag(1,5,6,13), PlayerMode.multi),
    ], parentRegion="The Field"),
    
    "Infiltration of Hyrule Castle": ZfsaRegion("Infiltration of Hyrule Castle", 43, BASE_LOCATION_OFFSET+303, Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 2)]), [
        Key("Outside Jail Key", BASE_LOCATION_OFFSET+304, LocationFlag(4,6,0,16), Requirements([[ItemType.boomerang]])),
        Key("Basement Stairs Room Pearl", BASE_LOCATION_OFFSET+305, LocationFlag(0,3,0,15), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key")])),
    ], [
        Chest("Outside Jail Chest", BASE_LOCATION_OFFSET+306, LocationFlag(4,6,5,7), Requirements()),
        Chest("Wall East Chest 1", BASE_LOCATION_OFFSET+307, LocationFlag(2,5,0,0), Requirements()),
        Chest("Wall East Chest 2", BASE_LOCATION_OFFSET+308, LocationFlag(2,5,0,1), Requirements()),
        Chest("Wall West Chest 1", BASE_LOCATION_OFFSET+309, LocationFlag(1,5,0,0), Requirements()),
        Chest("Wall West Chest 2", BASE_LOCATION_OFFSET+310, LocationFlag(1,5,0,1), Requirements()),
        Chest("Basement Stairs Room Chest", BASE_LOCATION_OFFSET+311, LocationFlag(0,3,0,0), Requirements()),
        Chest("Basement Stairs Room Moon Gate Chest", BASE_LOCATION_OFFSET+312, LocationFlag(0,3,1,0), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Chest("Eye Void Room Chest 1", BASE_LOCATION_OFFSET+313, LocationFlag(1,3,0,0), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key")])),
        Chest("Eye Void Room Chest 2", BASE_LOCATION_OFFSET+314, LocationFlag(1,3,0,1), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key")])),
        Chest("Eye Void Room Chest 3", BASE_LOCATION_OFFSET+315, LocationFlag(1,3,0,2), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key")])),
        Chest("Yard Jail Chest", BASE_LOCATION_OFFSET+316, LocationFlag(4,5,5,8), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 2)])),
        Chest("Yard Chest 1", BASE_LOCATION_OFFSET+317, LocationFlag(2,4,0,0), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 2)])),
        Chest("Yard Chest 2", BASE_LOCATION_OFFSET+318, LocationFlag(2,4,0,1), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 2)])),
    ], [
        Pedestal("Outside Jail Pedestal 1", BASE_LOCATION_OFFSET+319, LocationFlag(4,6,0,1), Requirements()),
        Pedestal("Outside Jail Pedestal 2", BASE_LOCATION_OFFSET+320, LocationFlag(4,6,0,2), Requirements()),
        Pedestal("Outside Jail Pedestal 3", BASE_LOCATION_OFFSET+321, LocationFlag(4,6,0,3), Requirements()),
        Pedestal("Outside Jail Pedestal 4", BASE_LOCATION_OFFSET+322, LocationFlag(4,6,0,4), Requirements()),
        Pedestal("Outside Jail Pedestal 5", BASE_LOCATION_OFFSET+323, LocationFlag(4,6,0,0), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Outside Jail Key")])),
        Pedestal("Basement Stairs Room Pedestal 1", BASE_LOCATION_OFFSET+324, LocationFlag(0,3,1,0), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Pedestal("Basement Stairs Room Pedestal 2", BASE_LOCATION_OFFSET+325, LocationFlag(0,3,1,1), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Pedestal("Basement Stairs Room Pedestal 3", BASE_LOCATION_OFFSET+326, LocationFlag(0,3,1,2), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Pedestal("Basement Stairs Room Pedestal 4", BASE_LOCATION_OFFSET+327, LocationFlag(0,3,1,3), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Pedestal("Basement Stairs Room Pedestal 5", BASE_LOCATION_OFFSET+328, LocationFlag(0,3,1,4), Requirements([], keys=[KeyType("Infiltration of Hyrule Castle Basement Stairs Moon Gate")])),
        Pedestal("Fire Void Room Pedestal 1", BASE_LOCATION_OFFSET+329, LocationFlag(2,3,6,0), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 3)])),
        Pedestal("Fire Void Room Pedestal 2", BASE_LOCATION_OFFSET+330, LocationFlag(2,3,6,1), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 3)])),
        Pedestal("Fire Void Room Pedestal 3", BASE_LOCATION_OFFSET+331, LocationFlag(2,3,6,2), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 3)])),
        Pedestal("Fire Void Room Pedestal 4", BASE_LOCATION_OFFSET+332, LocationFlag(2,3,6,3), Requirements([[ItemType.bow | ItemType.fire_rod | ItemType.pegasus_bootsL2]], keys=[KeyType("Infiltration of Hyrule Castle Progressive Basement Key", 3)])),
    ], [
        Door("Infiltration of Hyrule Castle Outside Jail Key", 1, DoorType.door, LocationFlag(4,6,0,0)),
        Door("Infiltration of Hyrule Castle Basement Stairs Moon Gate", 1, DoorType.moon_gate, LocationFlag(0,3,0,36)),
        Door("Infiltration of Hyrule Castle Progressive Basement Key", 1, DoorType.door, LocationFlag(0,3,0,2)),
        Door("Infiltration of Hyrule Castle Progressive Basement Key", 2, DoorType.door, LocationFlag(1,3,0,6)),
        Door("Infiltration of Hyrule Castle Progressive Basement Key", 3, DoorType.door, LocationFlag(2,3,0,0)),
    ], parentRegion="The Swamp"),
    
    
    "Lost Woods": ZfsaRegion("Lost Woods", 50, BASE_LOCATION_OFFSET+333, Requirements([[ItemType.shovel]]), [
        Key("South Woods Storage Key", BASE_LOCATION_OFFSET+334, LocationFlag(3,5,0,10), Requirements()),
        #South Woods Fetch(r23) guy gives power bracelet, make check?
    ], [
        Chest("North Woods Exit Passage Left Hole Chest", BASE_LOCATION_OFFSET+335, LocationFlag(3,1,5,0), Requirements([[ItemType.shovel]])),
        Chest("North Woods Exit Chest", BASE_LOCATION_OFFSET+336, LocationFlag(4,1,5,7), Requirements([[ItemType.shovel]])),
        Chest("East Woods Moon Gate Chest", BASE_LOCATION_OFFSET+337, LocationFlag(4,3,0,5), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("East Woods Switches Chest 1", BASE_LOCATION_OFFSET+338, LocationFlag(4,4,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Chest("East Woods Switches Chest 2", BASE_LOCATION_OFFSET+339, LocationFlag(4,4,0,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Chest("North Woods Storage Right Hole Chest", BASE_LOCATION_OFFSET+340, LocationFlag(2,1,5,5), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs, ItemType.shovel]])),
        Chest("North Woods Storage Left Hole Chest 1", BASE_LOCATION_OFFSET+341, LocationFlag(2,1,6,1), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs, ItemType.shovel]])),
        Chest("North Woods Storage Left Hole Chest 2", BASE_LOCATION_OFFSET+342, LocationFlag(2,1,6,2), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs, ItemType.shovel]])),
        Chest("North Woods Storage Left Hole Chest 3", BASE_LOCATION_OFFSET+343, LocationFlag(2,1,6,3), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs, ItemType.shovel]])),
        Chest("West Woods Switches Chest", BASE_LOCATION_OFFSET+344, LocationFlag(0,4,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Chest("Central Woods Kill Chest", BASE_LOCATION_OFFSET+345, LocationFlag(2,2,0,7), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("Central Woods Kill Chest 2", BASE_LOCATION_OFFSET+346, LocationFlag(2,2,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], player_mode=PlayerMode.multi)),
        Chest("Central Woods Kill Chest 3", BASE_LOCATION_OFFSET+347, LocationFlag(2,2,0,6), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], player_mode=PlayerMode.multi)),
        Chest("Central Woods Right Chest", BASE_LOCATION_OFFSET+348, LocationFlag(1,3,0,3), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("Central Woods Left Chest", BASE_LOCATION_OFFSET+349, LocationFlag(1,3,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Chest("West Woods Battle 2 Chest", BASE_LOCATION_OFFSET+350, LocationFlag(1,2,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs, ItemType.bow]], power_bracelet=True)),
        Chest("South Woods Pot Storage Chest 1", BASE_LOCATION_OFFSET+351, LocationFlag(2,5,0,12), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("South Woods Pot Storage Chest 2", BASE_LOCATION_OFFSET+352, LocationFlag(2,5,0,22), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("South Woods Pot Storage Chest 3", BASE_LOCATION_OFFSET+353, LocationFlag(2,5,0,26), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]])),
        Chest("South Woods Pot Storage Chest 4", BASE_LOCATION_OFFSET+354, LocationFlag(2,5,0,27), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], player_mode=PlayerMode.multi)),
        Chest("South Woods Pot Storage Chest 5", BASE_LOCATION_OFFSET+355, LocationFlag(2,5,0,25), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], player_mode=PlayerMode.multi)),
    ], [
        Pedestal("North Woods Exit Pedestal", BASE_LOCATION_OFFSET+356, LocationFlag(4,1,5,0), Requirements([[ItemType.shovel]])),
        Pedestal("North Woods Storage Pedestal 1", BASE_LOCATION_OFFSET+357, LocationFlag(2,1,2,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Lost Woods North Woods Storage Key")])),
        Pedestal("North Woods Storage Pedestal 2", BASE_LOCATION_OFFSET+358, LocationFlag(2,1,2,1), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Lost Woods North Woods Storage Key")])),
        Pedestal("North Woods Storage Pedestal 3", BASE_LOCATION_OFFSET+359, LocationFlag(2,1,2,2), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Lost Woods North Woods Storage Key")])),
        Pedestal("North Woods Storage Pedestal 4", BASE_LOCATION_OFFSET+360, LocationFlag(2,1,2,3), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], keys=[KeyType("Lost Woods North Woods Storage Key")])),
        Pedestal("East Woods Moon Gate Pedestal 1", BASE_LOCATION_OFFSET+361, LocationFlag(4,3,1,0), Requirements([], keys=[KeyType("Lost Woods East Woods Moon Gate")])),
        Pedestal("East Woods Moon Gate Pedestal 2", BASE_LOCATION_OFFSET+362, LocationFlag(4,3,1,1), Requirements([], keys=[KeyType("Lost Woods East Woods Moon Gate")])),
        Pedestal("West Woods Switches Pedestal 1", BASE_LOCATION_OFFSET+363, LocationFlag(0,4,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Pedestal("West Woods Switches Pedestal 2", BASE_LOCATION_OFFSET+364, LocationFlag(0,4,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Pedestal("West Woods Switches Pedestal 3", BASE_LOCATION_OFFSET+365, LocationFlag(0,4,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Pedestal("West Woods Switches Pedestal 4", BASE_LOCATION_OFFSET+366, LocationFlag(0,4,5,3), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.bombs]], power_bracelet=True)),
        Pedestal("South Woods Storage Pedestal 1", BASE_LOCATION_OFFSET+367, LocationFlag(3,5,2,0), Requirements([], keys=[KeyType("Lost Woods South Woods Storage Key")])),
        Pedestal("South Woods Storage Pedestal 2", BASE_LOCATION_OFFSET+368, LocationFlag(3,5,2,1), Requirements([], keys=[KeyType("Lost Woods South Woods Storage Key")])),
        Pedestal("South Woods Storage Pedestal 3", BASE_LOCATION_OFFSET+369, LocationFlag(3,5,2,2), Requirements([], keys=[KeyType("Lost Woods South Woods Storage Key")])),
        Pedestal("South Woods Storage Pedestal 4", BASE_LOCATION_OFFSET+370, LocationFlag(3,5,2,3), Requirements([], keys=[KeyType("Lost Woods South Woods Storage Key")])),
    ], [
        Door("Lost Woods East Woods Moon Gate", 1, DoorType.moon_gate, LocationFlag(4,3,0,2)),
        Door("Lost Woods North Woods Storage Key", 1, DoorType.door, LocationFlag(2,1,2,0)),
        Door("Lost Woods South Woods Storage Key", 1, DoorType.door, LocationFlag(3,5,2,0)),
    ]),
    
    "Kakariko Village": ZfsaRegion("Kakariko Village", 51, BASE_LOCATION_OFFSET+371, Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True), [], [
        Chest("South East House Chest 1", BASE_LOCATION_OFFSET+372, LocationFlag(1,3,2,2), Requirements([], keys=[KeyType("Kakariko Village South East House Key")])),
        Chest("South East House Chest 2", BASE_LOCATION_OFFSET+373, LocationFlag(1,3,2,5), Requirements([], keys=[KeyType("Kakariko Village South East House Key")])),
        Chest("South East House Chest 3", BASE_LOCATION_OFFSET+374, LocationFlag(1,3,2,6), Requirements([], keys=[KeyType("Kakariko Village South East House Key")])),
        Chest("South West Left House Chest", BASE_LOCATION_OFFSET+375, LocationFlag(0,3,2,3), Requirements()),
        Chest("South West Right Yard Chest 1", BASE_LOCATION_OFFSET+376, LocationFlag(0,3,6,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
        Chest("South West Right Yard Chest 2", BASE_LOCATION_OFFSET+377, LocationFlag(0,3,6,1), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
        Chest("South West Left Hole Chest", BASE_LOCATION_OFFSET+378, LocationFlag(0,3,6,6), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
        Chest("North West Chest", BASE_LOCATION_OFFSET+379, LocationFlag(0,2,0,0), Requirements([[ItemType.bombs]])),
        Chest("North East Chest 1", BASE_LOCATION_OFFSET+380, LocationFlag(1,2,0,2), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel]], power_bracelet=True)),
        Chest("North East Chest 2", BASE_LOCATION_OFFSET+381, LocationFlag(1,2,0,3), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel]], power_bracelet=True)),
        Chest("North East Chest 3", BASE_LOCATION_OFFSET+382, LocationFlag(1,2,0,4), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel]], power_bracelet=True)),
        Chest("North East Chest 4", BASE_LOCATION_OFFSET+383, LocationFlag(1,2,0,5), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel]], power_bracelet=True)),
        Chest("North East House Chest 1", BASE_LOCATION_OFFSET+384, LocationFlag(1,2,2,0), Requirements([], power_bracelet=True)),
        Chest("North East House Chest 2", BASE_LOCATION_OFFSET+385, LocationFlag(1,2,2,1), Requirements([], power_bracelet=True)),
        Chest("Maze Chest", BASE_LOCATION_OFFSET+386, LocationFlag(1,1,0,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
        Chest("Lake Chest", BASE_LOCATION_OFFSET+387, LocationFlag(0,1,0,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
    ], [
        Pedestal("Entrance Pedestal", BASE_LOCATION_OFFSET+388, LocationFlag(1,4,6,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
        Pedestal("North West Pedestal 1", BASE_LOCATION_OFFSET+389, LocationFlag(0,2,4,0), Requirements()),
        Pedestal("North West Pedestal 2", BASE_LOCATION_OFFSET+390, LocationFlag(0,2,4,1), Requirements()),
        Pedestal("East Dig Pedestal", BASE_LOCATION_OFFSET+391, LocationFlag(2,3,2,0), Requirements()),
        Pedestal("Maze Pedestal", BASE_LOCATION_OFFSET+392, LocationFlag(1,1,5,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
    ], [
        Door("Kakariko Village South East House Key", 1, DoorType.door, LocationFlag(1,3,2,3)),
    ], jewel=Jewel("Green Royal Jewel", BASE_LOCATION_OFFSET+393, LocationFlag(6,8,0,18), Requirements([[ItemType.pegasus_boots | ItemType.bombs, ItemType.shovel, ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
    parentRegion="Lost Woods"),
    
    "Temple of Darkness": ZfsaRegion("Temple of Darkness", 53, BASE_LOCATION_OFFSET+394, Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 5)]), [
        Key("1F Stairs Key", BASE_LOCATION_OFFSET+395, LocationFlag(2,4,5,30), Requirements()),
    ], [
        Chest("Entrance Chest 1", BASE_LOCATION_OFFSET+396, LocationFlag(2,6,0,0), Requirements()),
        Chest("Entrance Chest 2", BASE_LOCATION_OFFSET+397, LocationFlag(2,6,0,1), Requirements()),
        Chest("Entrance Chest 3", BASE_LOCATION_OFFSET+398, LocationFlag(2,6,0,2), Requirements()),
        Chest("Top Stairs Right Chest", BASE_LOCATION_OFFSET+399, LocationFlag(2,4,0,0), Requirements([], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Top Stairs Center Chest", BASE_LOCATION_OFFSET+400, LocationFlag(2,4,0,2), Requirements()),
        Chest("Top Stairs Top Chest 1", BASE_LOCATION_OFFSET+401, LocationFlag(2,4,0,4), Requirements([], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Top Stairs Top Chest 2", BASE_LOCATION_OFFSET+402, LocationFlag(2,4,0,5), Requirements([], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Top Stairs Hole Chest", BASE_LOCATION_OFFSET+403, LocationFlag(2,4,6,0), Requirements([], special_temple_of_darkness=True)),
        Chest("Spike Room Right Chest", BASE_LOCATION_OFFSET+404, LocationFlag(5,3,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Spike Room Left Center Chest 1", BASE_LOCATION_OFFSET+405, LocationFlag(3,3,0,8), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Spike Room Left Center Chest 2", BASE_LOCATION_OFFSET+406, LocationFlag(3,3,0,9), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key")])),
        Chest("Spike Room Left Left Chest 1", BASE_LOCATION_OFFSET+407, LocationFlag(3,3,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Spike Room Left Left Chest 2", BASE_LOCATION_OFFSET+408, LocationFlag(3,3,0,1), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Spike Room Left Left Chest 3", BASE_LOCATION_OFFSET+409, LocationFlag(3,3,0,2), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Spike Room Left Left Chest 4", BASE_LOCATION_OFFSET+410, LocationFlag(3,3,0,3), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Void I Room Chest", BASE_LOCATION_OFFSET+411, LocationFlag(5,2,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 2)])),
        Chest("Void I Room Moon Gate Chest", BASE_LOCATION_OFFSET+412, LocationFlag(5,2,1,3), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 2)])),
        Chest("Void Intersection Chest", BASE_LOCATION_OFFSET+413, LocationFlag(4,2,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Chest("B1 Spike Room Chest", BASE_LOCATION_OFFSET+414, LocationFlag(4,3,0,30), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Chest("Void Room Left Chest 1", BASE_LOCATION_OFFSET+415, LocationFlag(3,2,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Void Room Left Chest 2", BASE_LOCATION_OFFSET+416, LocationFlag(3,2,0,1), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])),
        Chest("Dark Room Chest 1", BASE_LOCATION_OFFSET+417, LocationFlag(2,3,2,0), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])), #, lamp_for_dark=True
        Chest("Dark Room Chest 2", BASE_LOCATION_OFFSET+418, LocationFlag(2,3,2,1), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])), #, lamp_for_dark=True
        Chest("Dark Room Chest 3", BASE_LOCATION_OFFSET+419, LocationFlag(2,3,2,2), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 4)])), #, lamp_for_dark=True
        Chest("Color Maze Room Top Chest 1", BASE_LOCATION_OFFSET+420, LocationFlag(2,1,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Color Maze Room Top Chest 2", BASE_LOCATION_OFFSET+421, LocationFlag(2,1,0,1), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Color Maze Room Center Chest", BASE_LOCATION_OFFSET+422, LocationFlag(2,1,0,8), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Secret Room Chest", BASE_LOCATION_OFFSET+423, LocationFlag(2,2,0,0), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Bouncy Room Top Chest 1", BASE_LOCATION_OFFSET+424, LocationFlag(1,2,0,0), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Bouncy Room Top Chest 2", BASE_LOCATION_OFFSET+425, LocationFlag(1,2,0,1), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
        Chest("Bouncy Room Bottom Chest", BASE_LOCATION_OFFSET+426, LocationFlag(1,2,0,2), Requirements([[ItemType.magic_hammer, ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Temple of Darkness Progressive Key", 5)])),
    ], [
        Pedestal("Entrance Pedestal", BASE_LOCATION_OFFSET+427, LocationFlag(2,6,0,0), Requirements()),
        Pedestal("Top Stairs Pedestal", BASE_LOCATION_OFFSET+428, LocationFlag(2,4,6,0), Requirements()),
        Pedestal("Spike Room Down Pedestal 1", BASE_LOCATION_OFFSET+429, LocationFlag(4,4,0,2), Requirements([], keys=[KeyType("Temple of Darkness Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("Spike Room Down Pedestal 2", BASE_LOCATION_OFFSET+430, LocationFlag(4,4,0,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("Spike Room Down Pedestal 3", BASE_LOCATION_OFFSET+431, LocationFlag(4,4,0,1), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("Spike Room Right Pedestal", BASE_LOCATION_OFFSET+432, LocationFlag(5,3,1,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 2)], player_mode=PlayerMode.single)),
        Pedestal("Void I Room Pedestal", BASE_LOCATION_OFFSET+433, LocationFlag(5,2,1,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 2)])),
        Pedestal("Void Intersection Left Pedestal 1", BASE_LOCATION_OFFSET+434, LocationFlag(4,2,2,0), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Left Pedestal 2", BASE_LOCATION_OFFSET+435, LocationFlag(4,2,2,1), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Left Pedestal 3", BASE_LOCATION_OFFSET+436, LocationFlag(4,2,2,2), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Left Pedestal 4", BASE_LOCATION_OFFSET+437, LocationFlag(4,2,2,3), Requirements([[ItemType.magic_hammer]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Right Pedestal 1", BASE_LOCATION_OFFSET+438, LocationFlag(4,2,3,0), Requirements([[ItemType.magic_hammer, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Right Pedestal 2", BASE_LOCATION_OFFSET+439, LocationFlag(4,2,3,1), Requirements([[ItemType.magic_hammer, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Right Pedestal 3", BASE_LOCATION_OFFSET+440, LocationFlag(4,2,3,2), Requirements([[ItemType.magic_hammer, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
        Pedestal("Void Intersection Right Pedestal 4", BASE_LOCATION_OFFSET+441, LocationFlag(4,2,3,3), Requirements([[ItemType.magic_hammer, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Temple of Darkness Progressive Key", 3)])),
    ], [
        Door("Temple of Darkness Progressive Key", 1, DoorType.door, LocationFlag(2,4,0,1)),
        Door("Temple of Darkness Progressive Key", 2, DoorType.moon_gate, LocationFlag(5,3,0,18), PlayerMode.single),
        Door("Temple of Darkness Progressive Key", 2, DoorType.moon_gate, LocationFlag(5,3,0,5), PlayerMode.multi),
        Door("Temple of Darkness Progressive Key", 3, DoorType.door, LocationFlag(5,2,1,1)),
        Door("Temple of Darkness Progressive Key", 4, DoorType.door, LocationFlag(4,2,0,1)),
        Door("Temple of Darkness Progressive Key", 5, DoorType.door, LocationFlag(3,1,0,0)),
        Door("Temple of Darkness Secret Room Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,2,0,190)),
    ], parentRegion="Kakariko Village"),
    
    
    "Desert of Doubt": ZfsaRegion("Desert of Doubt", 60, BASE_LOCATION_OFFSET+442, Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True), [], [
        Chest("Gerudo Town Center House Chest 1", BASE_LOCATION_OFFSET+443, LocationFlag(1,5,3,1), Requirements()),
        Chest("Gerudo Town Center House Chest 2", BASE_LOCATION_OFFSET+444, LocationFlag(1,5,3,2), Requirements()),
        Chest("Gerudo Town Center House Chest 3", BASE_LOCATION_OFFSET+445, LocationFlag(1,5,3,3), Requirements()),
        Chest("Gerudo Town Left House Chest", BASE_LOCATION_OFFSET+446, LocationFlag(1,5,4,2), Requirements()),
        Chest("Gerudo Town North Chest", BASE_LOCATION_OFFSET+447, LocationFlag(1,4,7,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs]])),
        Chest("Gerudo Town North East Chest 1", BASE_LOCATION_OFFSET+448, LocationFlag(2,4,5,0), Requirements([[ItemType.pegasus_boots | ItemType.bombs]])),
        Chest("Gerudo Town North East Chest 2", BASE_LOCATION_OFFSET+449, LocationFlag(2,4,5,1), Requirements([[ItemType.pegasus_boots | ItemType.bombs]])),
        Chest("Gerudo Town North East Chest 3", BASE_LOCATION_OFFSET+450, LocationFlag(2,4,5,2), Requirements([[ItemType.pegasus_boots | ItemType.bombs]])),
        Chest("Zuna Village South West Sand Chest 1", BASE_LOCATION_OFFSET+451, LocationFlag(2,3,4,0), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Sand Chest 2", BASE_LOCATION_OFFSET+452, LocationFlag(2,3,4,1), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Cave Chest 1", BASE_LOCATION_OFFSET+453, LocationFlag(2,3,5,10), Requirements([[ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Cave Chest 2", BASE_LOCATION_OFFSET+454, LocationFlag(2,3,6,10), Requirements([[ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Cave Chest 3", BASE_LOCATION_OFFSET+455, LocationFlag(2,3,6,18), Requirements([[ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Cave Chest 4", BASE_LOCATION_OFFSET+456, LocationFlag(2,3,7,1), Requirements([[ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South West Cave Chest 5", BASE_LOCATION_OFFSET+457, LocationFlag(2,3,7,2), Requirements([[ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Zuna Village South Chest", BASE_LOCATION_OFFSET+458, LocationFlag(3,3,5,0), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], desert_cactus=True, gap_regroup=True)),
        Chest("Zuna Village Bottom Right House Chest 1", BASE_LOCATION_OFFSET+459, LocationFlag(3,2,2,0), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], desert_cactus=True)),
        Chest("Zuna Village Bottom Right House Chest 2", BASE_LOCATION_OFFSET+460, LocationFlag(3,2,2,1), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], desert_cactus=True)),
        Chest("Zuna Village Top House Chest 1", BASE_LOCATION_OFFSET+461, LocationFlag(3,2,3,7), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], desert_cactus=True)),
        Chest("Zuna Village Top House Chest 2", BASE_LOCATION_OFFSET+462, LocationFlag(3,2,3,8), Requirements([], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], desert_cactus=True)),
        Chest("Desert Trap Chest 1", BASE_LOCATION_OFFSET+463, LocationFlag(1,3,0,0), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")])),
        Chest("Desert Trap Chest 2", BASE_LOCATION_OFFSET+464, LocationFlag(1,3,0,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Trap Chest 3", BASE_LOCATION_OFFSET+465, LocationFlag(1,3,0,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Trap Cave Chest", BASE_LOCATION_OFFSET+466, LocationFlag(1,3,5,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Crater Sand Chest", BASE_LOCATION_OFFSET+467, LocationFlag(0,3,5,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Crater Hole Chest 1", BASE_LOCATION_OFFSET+468, LocationFlag(0,3,6,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Crater Hole Chest 2", BASE_LOCATION_OFFSET+469, LocationFlag(0,3,7,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Crater Bomb Cave Chest 1", BASE_LOCATION_OFFSET+470, LocationFlag(0,3,7,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
        Chest("Desert Crater Bomb Cave Chest 2", BASE_LOCATION_OFFSET+471, LocationFlag(0,3,7,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
    ], [
        Pedestal("Gerudo Town North Pedestal 1", BASE_LOCATION_OFFSET+472, LocationFlag(1,4,6,0), Requirements()),
        Pedestal("Gerudo Town North Pedestal 2", BASE_LOCATION_OFFSET+473, LocationFlag(1,4,6,1), Requirements()),
        Pedestal("Gerudo Town North Pedestal 3", BASE_LOCATION_OFFSET+474, LocationFlag(1,4,6,2), Requirements()),
        Pedestal("Gerudo Town North Pedestal 4", BASE_LOCATION_OFFSET+475, LocationFlag(1,4,6,3), Requirements()),
    ], [
        Door("Desert of Doubt Gerudo Town North East Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,4,0,22)),
    ], jewel=Jewel("Red Royal Jewel", BASE_LOCATION_OFFSET+476, LocationFlag(0,1,0,18), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Desert of Doubt Gerudo Town North East Moon Gate")], gap_bigest_regroup=True, desert_death_clip=True)),
    ),
    
    "Desert Temple": ZfsaRegion("Desert Temple", 61, BASE_LOCATION_OFFSET+477, Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key", 3)]), [
        Key("Right Wing Key", BASE_LOCATION_OFFSET+478, LocationFlag(4,6,0,11), Requirements([[ItemType.magic_hammer]])),#This is a Hammer Bulge
        Key("Laser Room Key", BASE_LOCATION_OFFSET+479, LocationFlag(3,4,1,29), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key"), KeyType("Desert Temple Laser Room Moon Gate")])),
        Key("Armos Circle Key", BASE_LOCATION_OFFSET+480, LocationFlag(2,3,0,68), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key", 2)])),
    ], [
        Chest("Laser Room Right Chest", BASE_LOCATION_OFFSET+481, LocationFlag(3,4,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("Laser Room Left Chest", BASE_LOCATION_OFFSET+482, LocationFlag(3,4,0,1), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("Laser Room Center Chest", BASE_LOCATION_OFFSET+483, LocationFlag(3,4,0,4), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("Eyegore Room Right Chest", BASE_LOCATION_OFFSET+484, LocationFlag(3,3,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("Eyegore Room Left Chest", BASE_LOCATION_OFFSET+485, LocationFlag(3,3,0,1), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("North Switch Room Chest 1", BASE_LOCATION_OFFSET+486, LocationFlag(3,2,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Chest("North Switch Room Chest 2", BASE_LOCATION_OFFSET+487, LocationFlag(3,2,0,1), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
    ], [
        Pedestal("East Wing Pedestal 1", BASE_LOCATION_OFFSET+488, LocationFlag(5,6,0,0), Requirements()),
        Pedestal("East Wing Pedestal 2", BASE_LOCATION_OFFSET+489, LocationFlag(5,6,0,1), Requirements()),
        Pedestal("East Wing Pedestal 3", BASE_LOCATION_OFFSET+490, LocationFlag(5,6,0,2), Requirements()),
        Pedestal("East Wing Pedestal 4", BASE_LOCATION_OFFSET+491, LocationFlag(5,6,0,3), Requirements()),
        Pedestal("Pull Switch Room Pedestal 1", BASE_LOCATION_OFFSET+492, LocationFlag(3,5,5,0), Requirements([], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Pull Switch Room Pedestal 2", BASE_LOCATION_OFFSET+493, LocationFlag(3,5,5,1), Requirements([], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Pull Switch Room Pedestal 3", BASE_LOCATION_OFFSET+494, LocationFlag(3,5,5,2), Requirements([], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Pull Switch Room Pedestal 4", BASE_LOCATION_OFFSET+495, LocationFlag(3,5,5,3), Requirements([], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Eyegore Room Pedestal 1", BASE_LOCATION_OFFSET+496, LocationFlag(3,3,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Eyegore Room Pedestal 2", BASE_LOCATION_OFFSET+497, LocationFlag(3,3,0,1), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Eyegore Room Pedestal 3", BASE_LOCATION_OFFSET+498, LocationFlag(3,3,0,2), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Eyegore Room Pedestal 4", BASE_LOCATION_OFFSET+499, LocationFlag(3,3,0,3), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key")])),
        Pedestal("Armos Circle Pedestal", BASE_LOCATION_OFFSET+500, LocationFlag(2,3,0,0), Requirements([[ItemType.bow]], keys=[KeyType("Desert Temple Progressive Key", 2)])),
    ], [
        Door("Desert Temple Progressive Key", 1, DoorType.door, LocationFlag(4,6,0,0)),
        Door("Desert Temple Progressive Key", 2, DoorType.door, LocationFlag(3,4,0,2)),
        Door("Desert Temple Progressive Key", 3, DoorType.door, LocationFlag(2,3,0,0)),
        Door("Desert Temple Laser Room Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,4,0,18)),
    ], parentRegion="Desert of Doubt"),
    
    "Pyramid": ZfsaRegion("Pyramid", 63, BASE_LOCATION_OFFSET+501, Requirements([[ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key")]), [
        Key("North West Key", BASE_LOCATION_OFFSET+502, LocationFlag(0,4,0,21), Requirements([[ItemType.boomerang | ItemType.bow | ItemType.slingshot | ItemType.bombsL2]])),
        Key("South East Pearl", BASE_LOCATION_OFFSET+503, LocationFlag(3,5,0,63), Requirements([], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid South East Progressive Key")])),
    ], [
        Chest("South Corridor Chest 1", BASE_LOCATION_OFFSET+504, LocationFlag(1,7,0,0), Requirements()),
        Chest("South Corridor Chest 2", BASE_LOCATION_OFFSET+505, LocationFlag(1,7,0,1), Requirements()),
        Chest("South Corridor Hidden Chest", BASE_LOCATION_OFFSET+506, LocationFlag(1,7,5,9), Requirements()),
        Chest("Small Rooms Top Chest", BASE_LOCATION_OFFSET+507, LocationFlag(1,6,0,0), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Chest("Small Rooms Bottom Chest", BASE_LOCATION_OFFSET+508, LocationFlag(1,6,0,1), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Chest("North East Chest 1", BASE_LOCATION_OFFSET+509, LocationFlag(3,4,0,0), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Pyramid South Corridor Key")])),
        Chest("North East Chest 2", BASE_LOCATION_OFFSET+510, LocationFlag(3,4,0,1), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Pyramid South Corridor Key")])),
        Chest("Center Moon Gate Center Chest", BASE_LOCATION_OFFSET+511, LocationFlag(2,4,1,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")], gap_big_regroup=True)),
        Chest("Center Moon Gate Left Chest", BASE_LOCATION_OFFSET+512, LocationFlag(2,4,1,22), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Moon Gate Right Chest", BASE_LOCATION_OFFSET+513, LocationFlag(2,4,1,28), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 1", BASE_LOCATION_OFFSET+514, LocationFlag(1,4,0,0), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 2", BASE_LOCATION_OFFSET+515, LocationFlag(1,4,0,1), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 3", BASE_LOCATION_OFFSET+516, LocationFlag(1,4,0,2), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 4", BASE_LOCATION_OFFSET+517, LocationFlag(1,4,0,3), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        #Chest("Center Room Big Chest", BASE_LOCATION_OFFSET+518, LocationFlag(1,4,0,4), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate"), KeyType("Pyramid Big Key")])),
        Chest("Center Room Chest 5", BASE_LOCATION_OFFSET+519, LocationFlag(1,4,0,5), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 6", BASE_LOCATION_OFFSET+520, LocationFlag(1,4,0,6), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 7", BASE_LOCATION_OFFSET+521, LocationFlag(1,4,0,7), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Chest 8", BASE_LOCATION_OFFSET+522, LocationFlag(1,4,0,8), Requirements([[ItemType.rocs_featherL2 | ItemType.pegasus_bootsL2, ItemType.pegasus_boots | ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid Center Moon Gate")])),
        Chest("Center Room Bomb Wall Chest", BASE_LOCATION_OFFSET+523, LocationFlag(1,4,6,0), Requirements([[ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key")])),
    ], [
        Pedestal("Center Corridor Pedestal 1", BASE_LOCATION_OFFSET+524, LocationFlag(1,5,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("Center Corridor Pedestal 2", BASE_LOCATION_OFFSET+525, LocationFlag(1,5,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("Center Corridor Pedestal 3", BASE_LOCATION_OFFSET+526, LocationFlag(1,5,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("Center Corridor Pedestal 4", BASE_LOCATION_OFFSET+527, LocationFlag(1,5,5,3), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("South West Pedestal 1", BASE_LOCATION_OFFSET+528, LocationFlag(0,5,0,0), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("South West Pedestal 2", BASE_LOCATION_OFFSET+529, LocationFlag(0,5,0,1), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("South West Pedestal 3", BASE_LOCATION_OFFSET+530, LocationFlag(0,5,0,2), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("South West Pedestal 4", BASE_LOCATION_OFFSET+531, LocationFlag(0,5,0,3), Requirements([], keys=[KeyType("Pyramid South Corridor Key")])),
        Pedestal("South East Pedestal 1", BASE_LOCATION_OFFSET+532, LocationFlag(3,5,1,0), Requirements([], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid South East Progressive Key", 2)])),
        Pedestal("South East Pedestal 2", BASE_LOCATION_OFFSET+533, LocationFlag(3,5,1,1), Requirements([], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid South East Progressive Key", 2)])),
        Pedestal("South East Pedestal 3", BASE_LOCATION_OFFSET+534, LocationFlag(3,5,1,2), Requirements([], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid South East Progressive Key", 2)])),
        Pedestal("South East Pedestal 4", BASE_LOCATION_OFFSET+535, LocationFlag(3,5,1,3), Requirements([], keys=[KeyType("Pyramid South Corridor Key"), KeyType("Pyramid South East Progressive Key", 2)])),
        Pedestal("North Corridor Pedestal", BASE_LOCATION_OFFSET+536, LocationFlag(2,3,2,0), Requirements([[ItemType.bombs]], keys=[KeyType("Pyramid South Corridor Key")])),
    ], [
        Door("Pyramid South Corridor Key", 1, DoorType.door, LocationFlag(1,7,0,2)),
        Door("Pyramid South East Progressive Key", 1, DoorType.door, LocationFlag(2,5,0,0)),
        Door("Pyramid South East Progressive Key", 2, DoorType.moon_gate, LocationFlag(3,5,0,14)),
        Door("Pyramid Center Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,4,0,5)),
        #Door("Pyramid Big Key", 1, DoorType.big_chest, LocationFlag(1,4,0,4)),
    ], parentRegion="Desert Temple"),
    
    
    "Frozen Hyrule": ZfsaRegion("Frozen Hyrule", 70, BASE_LOCATION_OFFSET+537, Requirements([[ItemType.fire_rod]], keys=[KeyType("Frozen Hyrule House West Moon Gate")]), [
        Key("House East Key", BASE_LOCATION_OFFSET+538, LocationFlag(4,6,0,7), Requirements([[ItemType.lamp | ItemType.fire_rod]])),#This is a Snowball
        Key("House East Blue Bracelet", BASE_LOCATION_OFFSET+539, LocationFlag(4,6,0,7), Requirements([[ItemType.pegasus_boots]])),
        Key("West Frozen Lake Pearl", BASE_LOCATION_OFFSET+540, LocationFlag(0,7,0,7), Requirements([[ItemType.lamp | ItemType.fire_rod]], power_bracelet=True)),
    ], [
        Chest("House South Chest", BASE_LOCATION_OFFSET+541, LocationFlag(3,7,6,7), Requirements()),
        Chest("East Wing Zigzag Chest", BASE_LOCATION_OFFSET+542, LocationFlag(4,4,5,0), Requirements()),
        Chest("House West Chest", BASE_LOCATION_OFFSET+543, LocationFlag(2,6,0,0), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Chest("House Chest", BASE_LOCATION_OFFSET+544, LocationFlag(3,6,2,3), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Chest("House North Chest", BASE_LOCATION_OFFSET+545, LocationFlag(3,5,0,0), Requirements([], power_bracelet=True)),
        Chest("West Frozen Lake Chest 1", BASE_LOCATION_OFFSET+546, LocationFlag(0,7,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bombs]], power_bracelet=True)),
        Chest("West Frozen Lake Chest 2", BASE_LOCATION_OFFSET+547, LocationFlag(0,7,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.bombs]], power_bracelet=True)),
        Chest("West Wing Chest", BASE_LOCATION_OFFSET+548, LocationFlag(1,6,0,0), Requirements([[ItemType.fire_rod]], power_bracelet=True)),
    ], [
        Pedestal("South Frozen Lake Pedestal 1", BASE_LOCATION_OFFSET+549, LocationFlag(2,8,5,0), Requirements()),
        Pedestal("South Frozen Lake Pedestal 2", BASE_LOCATION_OFFSET+550, LocationFlag(2,8,5,1), Requirements()),
        Pedestal("South Frozen Lake Pedestal 3", BASE_LOCATION_OFFSET+551, LocationFlag(2,8,5,2), Requirements()),
        Pedestal("South Frozen Lake Pedestal 4", BASE_LOCATION_OFFSET+552, LocationFlag(2,8,5,3), Requirements()),
        Pedestal("House Pedestal 1", BASE_LOCATION_OFFSET+553, LocationFlag(3,6,5,0), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Pedestal("House Pedestal 2", BASE_LOCATION_OFFSET+554, LocationFlag(3,6,5,1), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Pedestal("House Pedestal 3", BASE_LOCATION_OFFSET+555, LocationFlag(3,6,5,2), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Pedestal("House Pedestal 4", BASE_LOCATION_OFFSET+556, LocationFlag(3,6,5,3), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Pedestal("House Pedestal 5", BASE_LOCATION_OFFSET+557, LocationFlag(3,6,5,4), Requirements([], keys=[KeyType("Frozen Hyrule House Key")])),
        Pedestal("East Wing North Pedestal 1", BASE_LOCATION_OFFSET+558, LocationFlag(4,3,5,0), Requirements([[ItemType.bombs]])),
        Pedestal("East Wing North Pedestal 2", BASE_LOCATION_OFFSET+559, LocationFlag(4,3,5,1), Requirements([[ItemType.bombs]])),
        Pedestal("East Wing North Pedestal 3", BASE_LOCATION_OFFSET+560, LocationFlag(4,3,5,2), Requirements([[ItemType.bombs]])),
        Pedestal("East Wing North Pedestal 4", BASE_LOCATION_OFFSET+561, LocationFlag(4,3,5,3), Requirements([[ItemType.bombs]])),
        Pedestal("West Cave Pedestal 1", BASE_LOCATION_OFFSET+562, LocationFlag(1,7,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], power_bracelet=True, player_mode=PlayerMode.multi)),
        Pedestal("West Cave Pedestal 2", BASE_LOCATION_OFFSET+563, LocationFlag(1,7,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], power_bracelet=True, player_mode=PlayerMode.multi)),
    ], [
        Door("Frozen Hyrule House Key", 1, DoorType.door, LocationFlag(3,6,0,0)),
        Door("Frozen Hyrule House West Moon Gate", 1, DoorType.moon_gate, LocationFlag(2,6,0,21)),
    ], jewel=Jewel("Purple Royal Jewel", BASE_LOCATION_OFFSET+564, LocationFlag(2,1,0,18), Requirements([[ItemType.fire_rod]], keys=[KeyType("Frozen Hyrule House West Moon Gate")])),
    ),
    
    "The Ice Temple": ZfsaRegion("The Ice Temple", 71, BASE_LOCATION_OFFSET+565, Requirements([[ItemType.fire_rodL2]], keys=[KeyType("The Ice Temple Progressive Key", 4)], jewels=True), [], [
        Chest("Entrance Chest", BASE_LOCATION_OFFSET+566, LocationFlag(5,9,0,1), Requirements()),
        Chest("Bomb Break Puzzle Chest", BASE_LOCATION_OFFSET+567, LocationFlag(6,6,6,0), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Chest("T Split Center Chest", BASE_LOCATION_OFFSET+568, LocationFlag(5,6,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key")])),
        Chest("T Split Left Chest", BASE_LOCATION_OFFSET+569, LocationFlag(5,6,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key")])),
        Chest("T Split Right Chest", BASE_LOCATION_OFFSET+570, LocationFlag(5,6,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key")])),
        Chest("Void Zigzag Chest", BASE_LOCATION_OFFSET+571, LocationFlag(4,6,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key")])),
        Chest("Ice Wall Room Chest 1", BASE_LOCATION_OFFSET+572, LocationFlag(2,6,0,0), Requirements([[ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Ice Wall Room Chest 2", BASE_LOCATION_OFFSET+573, LocationFlag(2,6,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod | ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Bomb Slide Puzzle Chest 1", BASE_LOCATION_OFFSET+574, LocationFlag(3,3,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Bomb Slide Puzzle Chest 2", BASE_LOCATION_OFFSET+575, LocationFlag(3,3,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Block Puzzle Chest", BASE_LOCATION_OFFSET+576, LocationFlag(0,3,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Fairy Room Chest", BASE_LOCATION_OFFSET+577, LocationFlag(1,3,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("The Ice Temple Progressive Key", 2)])),
        Chest("Somaria Void Room East Chest 1", BASE_LOCATION_OFFSET+578, LocationFlag(3,2,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.pegasus_bootsL2 | ItemType.fire_rodL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
        Chest("Somaria Void Room East Chest 2", BASE_LOCATION_OFFSET+579, LocationFlag(3,2,0,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.pegasus_bootsL2 | ItemType.fire_rodL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
        Chest("Somaria Void Room East Chest 3", BASE_LOCATION_OFFSET+580, LocationFlag(3,2,0,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.pegasus_bootsL2 | ItemType.fire_rodL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
        Chest("Somaria Void Room East Chest 4", BASE_LOCATION_OFFSET+581, LocationFlag(3,2,0,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.pegasus_bootsL2 | ItemType.fire_rodL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
        Chest("Fire Puzzle Chest 1", BASE_LOCATION_OFFSET+582, LocationFlag(1,2,0,0), Requirements([[ItemType.fire_rodL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
        Chest("Fire Puzzle Chest 2", BASE_LOCATION_OFFSET+583, LocationFlag(1,2,0,1), Requirements([[ItemType.fire_rodL2]], keys=[KeyType("The Ice Temple Progressive Key", 3)])),
    ], [
        Pedestal("South Corridor Pedestal 1", BASE_LOCATION_OFFSET+584, LocationFlag(5,8,0,0), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("South Corridor Pedestal 2", BASE_LOCATION_OFFSET+585, LocationFlag(5,8,0,1), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("Bomb Break Puzzle Pedestal 1", BASE_LOCATION_OFFSET+586, LocationFlag(6,6,0,0), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("Bomb Break Puzzle Pedestal 2", BASE_LOCATION_OFFSET+587, LocationFlag(6,6,0,1), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("Bomb Break Puzzle Pedestal 3", BASE_LOCATION_OFFSET+588, LocationFlag(6,6,0,2), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("Bomb Break Puzzle Pedestal 4", BASE_LOCATION_OFFSET+589, LocationFlag(6,6,0,3), Requirements([], keys=[KeyType("The Ice Temple Progressive Key")])),
        Pedestal("2F Pedestal", BASE_LOCATION_OFFSET+590, LocationFlag(3,1,0,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.pegasus_bootsL2 | ItemType.fire_rodL2 | ItemType.rocs_featherL2]], keys=[KeyType("The Ice Temple Progressive Key", 4)])),
    ], [
        Door("The Ice Temple Progressive Key", 1, DoorType.door, LocationFlag(5,9,0,0)),
        Door("The Ice Temple Progressive Key", 2, DoorType.door, LocationFlag(2,6,0,2)),
        Door("The Ice Temple Progressive Key", 3, DoorType.door, LocationFlag(2,3,0,0)),
        Door("The Ice Temple Progressive Key", 4, DoorType.door, LocationFlag(2,2,0,0)),
    ], parentRegion="Frozen Hyrule"),
    
    "Tower of Winds": ZfsaRegion("Tower of Winds", 73, BASE_LOCATION_OFFSET+591, Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)], jewels=True, wind_tower=True), [
        Key("4F Key", BASE_LOCATION_OFFSET+592, LocationFlag(3,6,0,27), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
    ], [
        Chest("2F Chest 1", BASE_LOCATION_OFFSET+593, LocationFlag(3,8,7,4), Requirements()),
        Chest("2F Chest 2", BASE_LOCATION_OFFSET+594, LocationFlag(3,8,5,0), Requirements([], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("3F Chest", BASE_LOCATION_OFFSET+595, LocationFlag(3,7,0,6), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("3F Inside Left Chest", BASE_LOCATION_OFFSET+596, LocationFlag(3,7,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("3F Inside Right Chest", BASE_LOCATION_OFFSET+597, LocationFlag(3,7,6,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("4F Left Chest", BASE_LOCATION_OFFSET+598, LocationFlag(3,6,5,12), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("4F Right Chest", BASE_LOCATION_OFFSET+599, LocationFlag(3,6,5,13), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Chest("6F Top Chest 1", BASE_LOCATION_OFFSET+600, LocationFlag(3,4,5,7), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Chest("6F Top Chest 2", BASE_LOCATION_OFFSET+601, LocationFlag(3,4,5,8), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Chest("6F Bottom Chest", BASE_LOCATION_OFFSET+602, LocationFlag(3,4,7,6), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Chest("Boss Floor Chest", BASE_LOCATION_OFFSET+603, LocationFlag(3,1,5,7), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
    ], [
        Pedestal("2F Pedestal", BASE_LOCATION_OFFSET+604, LocationFlag(3,8,7,0), Requirements()),
        Pedestal("2F Pedestal 2", BASE_LOCATION_OFFSET+605, LocationFlag(3,8,7,1), Requirements([], player_mode=PlayerMode.multi)),
        Pedestal("2F Pedestal 3", BASE_LOCATION_OFFSET+606, LocationFlag(3,8,7,2), Requirements([], player_mode=PlayerMode.multi)),
        Pedestal("2F Pedestal 4", BASE_LOCATION_OFFSET+607, LocationFlag(3,8,7,3), Requirements([], player_mode=PlayerMode.multi)),
        Pedestal("3F Pedestal", BASE_LOCATION_OFFSET+608, LocationFlag(3,7,0,0), Requirements()),
        Pedestal("3F Inside Bottom Pedestal 1", BASE_LOCATION_OFFSET+609, LocationFlag(3,7,7,0), Requirements([], keys=[KeyType("Tower of Winds Progressive Key")])),
        Pedestal("3F Inside Bottom Pedestal 2", BASE_LOCATION_OFFSET+610, LocationFlag(3,7,7,1), Requirements([], keys=[KeyType("Tower of Winds Progressive Key")])),
        Pedestal("3F Inside Bottom Pedestal 3", BASE_LOCATION_OFFSET+611, LocationFlag(3,7,7,2), Requirements([], keys=[KeyType("Tower of Winds Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("3F Inside Bottom Pedestal 4", BASE_LOCATION_OFFSET+612, LocationFlag(3,7,7,3), Requirements([], keys=[KeyType("Tower of Winds Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("3F Inside Top Left Pedestal", BASE_LOCATION_OFFSET+613, LocationFlag(3,7,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Pedestal("3F Inside Top Left Pedestal 2", BASE_LOCATION_OFFSET+614, LocationFlag(3,7,5,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("3F Inside Top Right Pedestal", BASE_LOCATION_OFFSET+615, LocationFlag(3,7,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Pedestal("3F Inside Top Right Pedestal 2", BASE_LOCATION_OFFSET+616, LocationFlag(3,7,5,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("3F Inside Top Center Pedestal", BASE_LOCATION_OFFSET+617, LocationFlag(3,7,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Tower of Winds Progressive Key")])),
        Pedestal("3F Inside Top Center Pedestal 2", BASE_LOCATION_OFFSET+618, LocationFlag(3,7,5,2), Requirements([[ItemType.lamp | ItemType.fire_rod]], keys=[KeyType("Tower of Winds Progressive Key")], player_mode=PlayerMode.multi)),
        Pedestal("5F Pedestal 1", BASE_LOCATION_OFFSET+619, LocationFlag(3,5,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("5F Pedestal 2", BASE_LOCATION_OFFSET+620, LocationFlag(3,5,6,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("5F Pedestal 3", BASE_LOCATION_OFFSET+621, LocationFlag(3,5,6,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("5F Pedestal 4", BASE_LOCATION_OFFSET+622, LocationFlag(3,5,6,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("6F Pedestal 1", BASE_LOCATION_OFFSET+623, LocationFlag(3,4,7,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("6F Pedestal 2", BASE_LOCATION_OFFSET+624, LocationFlag(3,4,7,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("6F Pedestal 3", BASE_LOCATION_OFFSET+625, LocationFlag(3,4,7,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("6F Pedestal 4", BASE_LOCATION_OFFSET+626, LocationFlag(3,4,7,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("8F Pedestal 1", BASE_LOCATION_OFFSET+627, LocationFlag(3,2,7,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("8F Pedestal 2", BASE_LOCATION_OFFSET+628, LocationFlag(3,2,7,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("8F Pedestal 3", BASE_LOCATION_OFFSET+629, LocationFlag(3,2,7,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("8F Pedestal 4", BASE_LOCATION_OFFSET+630, LocationFlag(3,2,7,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("Boss Floor Pedestal 1", BASE_LOCATION_OFFSET+631, LocationFlag(3,1,6,0), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("Boss Floor Pedestal 2", BASE_LOCATION_OFFSET+632, LocationFlag(3,1,6,1), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("Boss Floor Pedestal 3", BASE_LOCATION_OFFSET+633, LocationFlag(3,1,6,2), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
        Pedestal("Boss Floor Pedestal 4", BASE_LOCATION_OFFSET+634, LocationFlag(3,1,6,3), Requirements([[ItemType.lamp | ItemType.fire_rod, ItemType.rocs_feather]], keys=[KeyType("Tower of Winds Progressive Key", 2)])),
    ], [
        Door("Tower of Winds Progressive Key", 1, DoorType.door, LocationFlag(3,8,5,1)),
        Door("Tower of Winds Progressive Key", 2, DoorType.door, LocationFlag(3,6,6,0)),
    ], parentRegion="The Ice Temple"),
    
    
    "Realm of the Heavens": ZfsaRegion("Realm of the Heavens", 80, BASE_LOCATION_OFFSET+635, Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombsL2]], keys=[KeyType("Realm of the Heavens East Side Key")]), [
        Key("South East Side Key", BASE_LOCATION_OFFSET+636, LocationFlag(3,5,0,11), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.magic_hammer]])),#This is a Hammer Bulge
    ], [
        Chest("South West Side Chest 1", BASE_LOCATION_OFFSET+637, LocationFlag(1,5,2,0), Requirements()),
        Chest("South West Side Chest 2", BASE_LOCATION_OFFSET+638, LocationFlag(1,5,2,1), Requirements()),
        Chest("North West Side Chest", BASE_LOCATION_OFFSET+639, LocationFlag(1,3,0,0), Requirements()),
        Chest("North West Side Top Left Chest 1", BASE_LOCATION_OFFSET+640, LocationFlag(1,3,2,0), Requirements()),
        Chest("North West Side Top Left Chest 2", BASE_LOCATION_OFFSET+641, LocationFlag(1,3,2,1), Requirements()),
        Chest("West Moving Clouds Chest", BASE_LOCATION_OFFSET+642, LocationFlag(2,4,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Chest("Rainbow Bridges Chest", BASE_LOCATION_OFFSET+643, LocationFlag(6,4,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Chest("Boss Arena Chest 1", BASE_LOCATION_OFFSET+644, LocationFlag(8,3,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombs]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Chest("Boss Arena Chest 2", BASE_LOCATION_OFFSET+645, LocationFlag(8,3,0,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombs]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Chest("Boss Arena Chest 3", BASE_LOCATION_OFFSET+646, LocationFlag(8,3,0,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombs]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Chest("Boss Arena Chest 4", BASE_LOCATION_OFFSET+647, LocationFlag(8,3,0,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bombs]], keys=[KeyType("Realm of the Heavens East Side Key")])),
    ], [
        Pedestal("South West Side Pedestal 1", BASE_LOCATION_OFFSET+648, LocationFlag(1,5,1,0), Requirements([], keys=[KeyType("Realm of the Heavens South West Side Moon Gate")])),
        Pedestal("South West Side Pedestal 2", BASE_LOCATION_OFFSET+649, LocationFlag(1,5,1,1), Requirements([], keys=[KeyType("Realm of the Heavens South West Side Moon Gate")])),
        Pedestal("South West Side Pedestal 3", BASE_LOCATION_OFFSET+650, LocationFlag(1,5,1,2), Requirements([], keys=[KeyType("Realm of the Heavens South West Side Moon Gate")])),
        Pedestal("South West Side Pedestal 4", BASE_LOCATION_OFFSET+651, LocationFlag(1,5,1,3), Requirements([], keys=[KeyType("Realm of the Heavens South West Side Moon Gate")])),
        Pedestal("North East Side Pedestal 1", BASE_LOCATION_OFFSET+652, LocationFlag(3,3,3,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Pedestal("North East Side Pedestal 2", BASE_LOCATION_OFFSET+653, LocationFlag(3,3,3,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Pedestal("North East Side Pedestal 3", BASE_LOCATION_OFFSET+654, LocationFlag(3,3,3,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Pedestal("North East Side Pedestal 4", BASE_LOCATION_OFFSET+655, LocationFlag(3,3,3,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]])),
        Pedestal("Rainbow Bridges Pedestal", BASE_LOCATION_OFFSET+656, LocationFlag(6,4,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Pedestal("Rainbow Bridges Pedestal 2", BASE_LOCATION_OFFSET+657, LocationFlag(6,4,0,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")], player_mode=PlayerMode.multi)),
        Pedestal("Rainbow Bridges Pedestal 3", BASE_LOCATION_OFFSET+658, LocationFlag(6,4,0,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")], player_mode=PlayerMode.multi)),
        Pedestal("Rainbow Bridges Pedestal 4", BASE_LOCATION_OFFSET+659, LocationFlag(6,4,0,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")], player_mode=PlayerMode.multi)),
        Pedestal("Moving Platform Pedestal 1", BASE_LOCATION_OFFSET+660, LocationFlag(7,3,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Pedestal("Moving Platform Pedestal 2", BASE_LOCATION_OFFSET+661, LocationFlag(7,3,0,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Pedestal("Moving Platform Pedestal 3", BASE_LOCATION_OFFSET+662, LocationFlag(7,3,0,2), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
        Pedestal("Moving Platform Pedestal 4", BASE_LOCATION_OFFSET+663, LocationFlag(7,3,0,3), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Realm of the Heavens East Side Key")])),
    ], [
        Door("Realm of the Heavens South West Side Moon Gate", 1, DoorType.moon_gate, LocationFlag(1,5,0,23)),
        Door("Realm of the Heavens East Side Key", 1, DoorType.door, LocationFlag(3,4,0,0)),
    ]),
    
    "The Dark Cloud": ZfsaRegion("The Dark Cloud", 82, BASE_LOCATION_OFFSET+664, Requirements([[ItemType.bow, ItemType.lamp | ItemType.fire_rod | ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound_side=True, jewels=True, wind_tower=True, zelda=True), [], [
        Chest("2D Entrance Chest", BASE_LOCATION_OFFSET+665, LocationFlag(1,9,2,0), Requirements()),
        Chest("2D Cannons Chest", BASE_LOCATION_OFFSET+666, LocationFlag(3,8,3,2), Requirements([[ItemType.bow]], jump_pound_side=True)),
        Chest("First Battle Chest", BASE_LOCATION_OFFSET+667, LocationFlag(5,8,0,0), Requirements([[ItemType.bow]], jump_pound_side=True)),
        Chest("Mole Maze Right Chest", BASE_LOCATION_OFFSET+668, LocationFlag(5,7,5,7), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Mole Maze Left Chest", BASE_LOCATION_OFFSET+669, LocationFlag(5,7,5,2), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        
        Chest("Windy Room Chest", BASE_LOCATION_OFFSET+670, LocationFlag(6,6,5,5), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        #Chest("Treasure Room Big Chest", BASE_LOCATION_OFFSET+671, LocationFlag(4,5,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True, keys=[KeyType("The Dark Cloud Big Key")])),
        Chest("Treasure Room Right Chest", BASE_LOCATION_OFFSET+672, LocationFlag(4,5,0,17), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 1", BASE_LOCATION_OFFSET+673, LocationFlag(4,5,0,1), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 2", BASE_LOCATION_OFFSET+674, LocationFlag(4,5,0,2), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 3", BASE_LOCATION_OFFSET+675, LocationFlag(4,5,0,9), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 4", BASE_LOCATION_OFFSET+676, LocationFlag(4,5,0,10), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 5", BASE_LOCATION_OFFSET+677, LocationFlag(4,5,0,3), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 6", BASE_LOCATION_OFFSET+678, LocationFlag(4,5,0,4), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 7", BASE_LOCATION_OFFSET+679, LocationFlag(4,5,0,11), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 8", BASE_LOCATION_OFFSET+680, LocationFlag(4,5,0,12), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 9", BASE_LOCATION_OFFSET+681, LocationFlag(4,5,0,5), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 10", BASE_LOCATION_OFFSET+682, LocationFlag(4,5,0,6), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 11", BASE_LOCATION_OFFSET+683, LocationFlag(4,5,0,13), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 12", BASE_LOCATION_OFFSET+684, LocationFlag(4,5,0,14), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 13", BASE_LOCATION_OFFSET+685, LocationFlag(4,5,0,7), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 14", BASE_LOCATION_OFFSET+686, LocationFlag(4,5,0,8), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 15", BASE_LOCATION_OFFSET+687, LocationFlag(4,5,0,15), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Treasure Room Chest 16", BASE_LOCATION_OFFSET+688, LocationFlag(4,5,0,16), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Merge Left Chest", BASE_LOCATION_OFFSET+689, LocationFlag(6,5,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Chest("Spike Maze South East Chest 1", BASE_LOCATION_OFFSET+690, LocationFlag(8,7,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze South East Chest 2", BASE_LOCATION_OFFSET+691, LocationFlag(8,7,0,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze East Chest 1", BASE_LOCATION_OFFSET+692, LocationFlag(8,6,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze East Chest 2", BASE_LOCATION_OFFSET+693, LocationFlag(8,6,0,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze East Chest 3", BASE_LOCATION_OFFSET+694, LocationFlag(8,6,0,2), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze West Chest", BASE_LOCATION_OFFSET+695, LocationFlag(7,6,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze North East Chest 1", BASE_LOCATION_OFFSET+696, LocationFlag(8,5,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze North East Chest 2", BASE_LOCATION_OFFSET+697, LocationFlag(8,5,0,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze North East Chest 3", BASE_LOCATION_OFFSET+698, LocationFlag(8,5,0,2), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Spike Maze North West Chest", BASE_LOCATION_OFFSET+699, LocationFlag(7,5,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Candle Room Chest 1", BASE_LOCATION_OFFSET+700, LocationFlag(6,3,0,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2, ItemType.lamp | ItemType.fire_rod | ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Chest("Candle Room Chest 2", BASE_LOCATION_OFFSET+701, LocationFlag(6,3,0,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2, ItemType.lamp | ItemType.fire_rod | ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
    ], [
        Pedestal("2D Entrance Pedestal", BASE_LOCATION_OFFSET+702, LocationFlag(1,9,5,0), Requirements()),
        Pedestal("2D Ascent Pedestal", BASE_LOCATION_OFFSET+703, LocationFlag(3,9,6,0), Requirements([[ItemType.bow]])),
        Pedestal("3D Entrance Pedestal 1", BASE_LOCATION_OFFSET+704, LocationFlag(5,9,0,0), Requirements([[ItemType.bow]], keys=[KeyType("The Dark Cloud 3D Moon Gate")], jump_pound_side=True)),
        Pedestal("3D Entrance Pedestal 2", BASE_LOCATION_OFFSET+705, LocationFlag(5,9,0,1), Requirements([[ItemType.bow]], keys=[KeyType("The Dark Cloud 3D Moon Gate")], jump_pound_side=True)),
        Pedestal("3D Entrance Pedestal 3", BASE_LOCATION_OFFSET+706, LocationFlag(5,9,0,2), Requirements([[ItemType.bow]], keys=[KeyType("The Dark Cloud 3D Moon Gate")], jump_pound_side=True)),
        Pedestal("3D Entrance Pedestal 4", BASE_LOCATION_OFFSET+707, LocationFlag(5,9,0,3), Requirements([[ItemType.bow]], keys=[KeyType("The Dark Cloud 3D Moon Gate")], jump_pound_side=True)),
        Pedestal("Windy Room Pedestal 1", BASE_LOCATION_OFFSET+708, LocationFlag(6,6,5,0), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Pedestal("Windy Room Pedestal 2", BASE_LOCATION_OFFSET+709, LocationFlag(6,6,5,1), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Pedestal("Windy Room Pedestal 3", BASE_LOCATION_OFFSET+710, LocationFlag(6,6,5,2), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Pedestal("Windy Room Pedestal 4", BASE_LOCATION_OFFSET+711, LocationFlag(6,6,5,3), Requirements([[ItemType.bow, ItemType.magic_hammer]], jump_pound_side=True)),
        Pedestal("Candle Room Left Pedestal 1", BASE_LOCATION_OFFSET+712, LocationFlag(6,3,5,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Pedestal("Candle Room Left Pedestal 2", BASE_LOCATION_OFFSET+713, LocationFlag(6,3,5,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Pedestal("Candle Room Right Pedestal 1", BASE_LOCATION_OFFSET+714, LocationFlag(6,3,6,0), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
        Pedestal("Candle Room Right Pedestal 2", BASE_LOCATION_OFFSET+715, LocationFlag(6,3,6,1), Requirements([[ItemType.bow, ItemType.magic_hammer | ItemType.pegasus_bootsL2]], jump_pound_side=True)),
    ], [
        Door("The Dark Cloud 3D Moon Gate", 1, DoorType.moon_gate, LocationFlag(5,9,0,43)),
        #Door("The Dark Cloud Big Key", 1, DoorType.big_chest, LocationFlag(4,5,0,0)),
        Door("The Dark Cloud Merge Left Moon Gate", 1, DoorType.door, LocationFlag(6,5,0,7)),
    ], jewel=Jewel("Dark Mirror", BASE_LOCATION_OFFSET+716, LocationFlag(6,2,0,17), Requirements([[ItemType.bow, ItemType.lamp | ItemType.fire_rod | ItemType.rocs_feather | ItemType.pegasus_bootsL2]], jump_pound_side=True, jewels=True, wind_tower=True, zelda=True))
    , parentRegion="Realm of the Heavens"),
    
    "Palace of Winds": ZfsaRegion("Palace of Winds", 83, BASE_LOCATION_OFFSET+717, Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2, ItemType.bow]], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True, jewels=True, wind_tower=True, zelda=True), [
        Key("2F North Key", BASE_LOCATION_OFFSET+718, LocationFlag(3,5,0,11), Requirements([], keys=4)),
    ], [
        Chest("Entrance Right RNG Chest 1-1", BASE_LOCATION_OFFSET+719, LocationFlag(4,8,0,0), Requirements()),
        Chest("Entrance Right RNG Chest 1-2", BASE_LOCATION_OFFSET+720, LocationFlag(4,8,0,2), Requirements()),
        Chest("Entrance Right RNG Chest 1-3", BASE_LOCATION_OFFSET+721, LocationFlag(4,8,0,4), Requirements()),
        Chest("Entrance Right RNG Chest 1-4", BASE_LOCATION_OFFSET+722, LocationFlag(4,8,0,6), Requirements()),
        Chest("Entrance Right RNG Chest 2-1", BASE_LOCATION_OFFSET+723, LocationFlag(4,8,0,1), Requirements()),
        Chest("Entrance Right RNG Chest 2-2", BASE_LOCATION_OFFSET+724, LocationFlag(4,8,0,3), Requirements()),
        Chest("Entrance Right RNG Chest 2-3", BASE_LOCATION_OFFSET+725, LocationFlag(4,8,0,5), Requirements()),
        Chest("Entrance Right RNG Chest 2-4", BASE_LOCATION_OFFSET+726, LocationFlag(4,8,0,7), Requirements()),
        Chest("Entrance Right RNG Chest 3-1", BASE_LOCATION_OFFSET+727, LocationFlag(4,8,0,8), Requirements()),
        Chest("Entrance Right RNG Chest 3-2", BASE_LOCATION_OFFSET+728, LocationFlag(4,8,0,10), Requirements()),
        Chest("Entrance Right RNG Chest 3-3", BASE_LOCATION_OFFSET+729, LocationFlag(4,8,0,12), Requirements()),
        Chest("Entrance Right RNG Chest 3-4", BASE_LOCATION_OFFSET+730, LocationFlag(4,8,0,14), Requirements()),
        Chest("Entrance Right RNG Chest 4-1", BASE_LOCATION_OFFSET+731, LocationFlag(4,8,0,9), Requirements()),
        Chest("Entrance Right RNG Chest 4-2", BASE_LOCATION_OFFSET+732, LocationFlag(4,8,0,11), Requirements()),
        Chest("Entrance Right RNG Chest 4-3", BASE_LOCATION_OFFSET+733, LocationFlag(4,8,0,13), Requirements()),
        Chest("Entrance Right RNG Chest 4-4", BASE_LOCATION_OFFSET+734, LocationFlag(4,8,0,15), Requirements()),
        Chest("2F East Chest", BASE_LOCATION_OFFSET+735, LocationFlag(4,6,0,6), Requirements()),
        Chest("2F South East Chest", BASE_LOCATION_OFFSET+736, LocationFlag(4,7,0,2), Requirements([[ItemType.magic_hammer]])),
        Chest("2F South East Inside Top Chest", BASE_LOCATION_OFFSET+737, LocationFlag(4,7,2,0), Requirements([[ItemType.magic_hammer]])),
        Chest("2F South East Inside Bottom Chest", BASE_LOCATION_OFFSET+738, LocationFlag(4,7,2,1), Requirements([[ItemType.magic_hammer]])),
        Chest("2F North East Center Chest 1", BASE_LOCATION_OFFSET+739, LocationFlag(4,5,0,0), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Center Chest 2", BASE_LOCATION_OFFSET+740, LocationFlag(4,5,0,7), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Left Chest 1", BASE_LOCATION_OFFSET+741, LocationFlag(4,5,0,1), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Left Chest 2", BASE_LOCATION_OFFSET+742, LocationFlag(4,5,0,2), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Right Chest 1", BASE_LOCATION_OFFSET+743, LocationFlag(4,5,0,3), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Right Chest 2", BASE_LOCATION_OFFSET+744, LocationFlag(4,5,0,5), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Underground 1 Chest 1", BASE_LOCATION_OFFSET+745, LocationFlag(4,5,5,0), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Underground 1 Chest 2", BASE_LOCATION_OFFSET+746, LocationFlag(4,5,5,1), Requirements([[ItemType.pegasus_bootsL2 | ItemType.rocs_featherL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F North East Underground 3 Chest", BASE_LOCATION_OFFSET+747, LocationFlag(4,5,7,0), Requirements([[ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds 2F East Key")])),
        Chest("2F Far West Chest 1", BASE_LOCATION_OFFSET+748, LocationFlag(1,6,2,0), Requirements([[ItemType.boomerang]])),
        Chest("2F Far West Chest 2", BASE_LOCATION_OFFSET+749, LocationFlag(1,6,2,1), Requirements([[ItemType.boomerang]])),
        Chest("2F North West Top Left Chest", BASE_LOCATION_OFFSET+750, LocationFlag(2,5,0,0), Requirements([[ItemType.bow]])),
        Chest("2F North West Top Right Chest", BASE_LOCATION_OFFSET+751, LocationFlag(2,5,0,14), Requirements([[ItemType.bow]])),
        Chest("2F North West Center Chest 1", BASE_LOCATION_OFFSET+752, LocationFlag(2,5,0,3), Requirements([[ItemType.bow]])),
        Chest("2F North West Center Chest 2", BASE_LOCATION_OFFSET+753, LocationFlag(2,5,0,15), Requirements([[ItemType.bow]])),
        Chest("2F Central Top Left Chest", BASE_LOCATION_OFFSET+754, LocationFlag(3,6,1,0), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate")])),# or 1 pearl if they are not progressive
        Chest("2F Central Top Right Chest", BASE_LOCATION_OFFSET+755, LocationFlag(3,6,1,4), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 2)])),# or 1 pearl if they are not progressive
        Chest("2F Central Bottom Left Chest", BASE_LOCATION_OFFSET+756, LocationFlag(3,6,1,3), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 3)])),# or 1 pearl if they are not progressive
        Chest("2F Central Bottom Right Chest", BASE_LOCATION_OFFSET+757, LocationFlag(3,6,1,7), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4)])),# or 1 pearl if they are not progressive
        Chest("2F North Flip Hole Chest", BASE_LOCATION_OFFSET+758, LocationFlag(4,4,5,0), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], bowless_gohma=True)),
        Chest("2F North Flip Flip Chest 1", BASE_LOCATION_OFFSET+759, LocationFlag(4,4,6,16), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], bowless_gohma=True)),
        Chest("2F North Flip Flip Chest 2", BASE_LOCATION_OFFSET+760, LocationFlag(4,4,6,17), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], bowless_gohma=True)),
        Chest("2F North Void Chest", BASE_LOCATION_OFFSET+761, LocationFlag(3,4,2,9), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B3F Chest", BASE_LOCATION_OFFSET+762, LocationFlag(9,4,0,8), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B4F Left Chest", BASE_LOCATION_OFFSET+763, LocationFlag(9,5,0,0), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B4F Right Chest", BASE_LOCATION_OFFSET+764, LocationFlag(9,5,0,1), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B5F Left Chest", BASE_LOCATION_OFFSET+765, LocationFlag(9,6,6,0), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B5F Right Chest 1", BASE_LOCATION_OFFSET+766, LocationFlag(9,6,6,1), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B5F Right Chest 2", BASE_LOCATION_OFFSET+767, LocationFlag(9,6,6,6), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Chest("Descent B6F Chest", BASE_LOCATION_OFFSET+768, LocationFlag(9,7,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
    ], [
        Pedestal("2F Central Pedestal 1", BASE_LOCATION_OFFSET+769, LocationFlag(3,6,0,0), Requirements()),
        Pedestal("2F Central Pedestal 2", BASE_LOCATION_OFFSET+770, LocationFlag(3,6,0,1), Requirements()),
        Pedestal("2F Central Pedestal 3", BASE_LOCATION_OFFSET+771, LocationFlag(3,6,0,2), Requirements()),
        Pedestal("2F Central Pedestal 4", BASE_LOCATION_OFFSET+772, LocationFlag(3,6,0,3), Requirements()),
        Pedestal("2F Central Pedestal 5", BASE_LOCATION_OFFSET+773, LocationFlag(3,6,0,4), Requirements()),
        Pedestal("2F Central Pedestal 6", BASE_LOCATION_OFFSET+774, LocationFlag(3,6,0,5), Requirements()),
        Pedestal("2F Central Pedestal 7", BASE_LOCATION_OFFSET+775, LocationFlag(3,6,0,6), Requirements()),
        Pedestal("2F Central Pedestal 8", BASE_LOCATION_OFFSET+776, LocationFlag(3,6,0,7), Requirements()),
        Pedestal("2F Central Pedestal 9", BASE_LOCATION_OFFSET+777, LocationFlag(3,6,0,8), Requirements()),
        Pedestal("2F Central Pedestal 10", BASE_LOCATION_OFFSET+778, LocationFlag(3,6,0,9), Requirements()),
        Pedestal("2F Central Pedestal 11", BASE_LOCATION_OFFSET+779, LocationFlag(3,6,0,10), Requirements()),
        Pedestal("2F Central Pedestal 12", BASE_LOCATION_OFFSET+780, LocationFlag(3,6,0,11), Requirements()),
        Pedestal("2F Central Pedestal 13", BASE_LOCATION_OFFSET+781, LocationFlag(3,6,0,12), Requirements()),
        Pedestal("2F Central Pedestal 14", BASE_LOCATION_OFFSET+782, LocationFlag(3,6,0,13), Requirements()),
        Pedestal("Descent B5F Pedestal 1", BASE_LOCATION_OFFSET+783, LocationFlag(9,6,5,0), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Pedestal("Descent B5F Pedestal 2", BASE_LOCATION_OFFSET+784, LocationFlag(9,6,5,1), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Pedestal("Descent B5F Pedestal 3", BASE_LOCATION_OFFSET+785, LocationFlag(9,6,5,2), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Pedestal("Descent B5F Pedestal 4", BASE_LOCATION_OFFSET+786, LocationFlag(9,6,5,3), Requirements([], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
        Pedestal("Descent B6F Pedestal", BASE_LOCATION_OFFSET+787, LocationFlag(9,7,0,0), Requirements([[ItemType.rocs_feather | ItemType.pegasus_bootsL2]], keys=[KeyType("Palace of Winds Progressive Moon Gate", 4), KeyType("Palace of Winds Progressive 2F North Key")], special_palace_of_winds=True)),
    ], [
        Door("Palace of Winds Progressive Moon Gate", 1, DoorType.moon_gate, LocationFlag(3,6,0,28)),
        Door("Palace of Winds Progressive Moon Gate", 2, DoorType.moon_gate, LocationFlag(3,6,0,29)),
        Door("Palace of Winds Progressive Moon Gate", 3, DoorType.moon_gate, LocationFlag(3,6,0,32)),
        Door("Palace of Winds Progressive Moon Gate", 4, DoorType.moon_gate, LocationFlag(3,6,0,33)),
        Door("Palace of Winds 2F East Key", 1, DoorType.door, LocationFlag(3,6,0,0)),
        Door("Palace of Winds Progressive 2F North Key", 1, DoorType.door, LocationFlag(3,5,0,0)),
        Door("Palace of Winds Progressive 2F North Key", 2, DoorType.door, LocationFlag(3,4,0,1)),
    ], parentRegion="The Dark Cloud"),
}
