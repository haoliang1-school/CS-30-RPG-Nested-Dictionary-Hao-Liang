#Nested Dictionaries - Hao Liang
#November 18, 2026

#This program uses nested dictionaries and dictionaries to store, process,
#and display interactions for my RPG

#character traits
king_traits={'Ability':'Divine Right to Rule',
             'Trait':'Ego Driven','Health':'2000'}                                                                                                         #defines a dictionary for the king's ability, trait, and health
knight_traits={'Ability':'Blessed','Trait':'Loyal','Health':'500'}                                                                                         #defines a dictionary for the knight's ability, trait, and health
warrior_traits={'Ability':'Beserker','Trait':'Fearless','Health':'100'}                                                                                    #defines a dictionary for the warrior's ability, trait, and health
characters_di={'king':king_traits,'knight':knight_traits,'warrior':warrior_traits}                                                                         #defines a nested dictionary to correspond character names with their traits            

#items
crown_item_di={'name':'Crown','description':"The representation of the king's power",
               'damage':'0','protection':'200'}                                                                                                            #defines a dictionary for the stat of the item crown
divine_sword_item_di={'name':'divine sword','description':"The king's sword",
                      'damage':'250','protection':'50'}                                                                                                    #defines a dictionary for the stat of the item divine sword
plated_armour_item_di={'name':'plated armour','description':"Shining armour, representing the diviness of the king",
                       'damage':'0','protection':'1000'}                                                                                                   #defines a dictionary for the stat of the item plated armour  
great_sword_item_di={'name':'great sword','description':"representation of the knight's loyalty, gifted by the king",
                     'damage':'50','protection':'0'}                                                                                                       #defines a dictionary for the stat of the item great sword
totem_of_blessing_item_di={'name':'totem of blessing','description':"an item blessed by the king--on use, grants the user temporary immortality",
                           'duration':'5 second'}                                                                                                          #defines a dictionary for the stat of the item totem of blessing
armour_of_the_loyal_item_di={'name':'armour of the loyal','description':"forged in inferno flames, only the ones with the purests hearts can wear them",
                             'damage':'0','protection':'500'}                                                                                              #defines a dictionary for the stat of the item armour of the loyal
battle_axe_item_di={'name':'battle axe','description':"a batte axe for strong fighters",'damage':'25','protection':'0'}                                    #defines a dictionary for the stat of the item battle axe

#inventories
king_inventory=[crown_item_di,divine_sword_item_di,plated_armour_item_di]                                                                                  #defines a list storing the king's items (king's inventory)
knight_inventory=[great_sword_item_di,totem_of_blessing_item_di,armour_of_the_loyal_item_di]                                                               #defines a list storing the knight's items (knight's inventory)
warrior_inventory=[battle_axe_item_di]                                                                                                                     #defines a list storing the warrior's items (warrior's inventory)
inventory_di={'king':king_inventory,'knight':knight_inventory,'warrior':warrior_inventory}                                                                 #defines a dictionary to correspond characters to their inventory                                                                             

#locations/tiles
locations_di={'king':'Castle','knight':'Castle','warrior':'Frontline',}                                                                                    #defines a dictionary that contains where each character's location
tiles_di={'Enemy Tile':'You must defeat the enemy on this tile to progress',
          'Camp Tile':'You can progress at anytime, you have access to all of your consumables',
          'Blank Tile':'Empty tile, nothing is found here',
          'Branch Tile':'Choose a branch to progress to, no turning back',
          'Random Tile':'A mysterious tile that nobody knows what it does'}                                                                                #defines a dictionary that stores game tiles and their functions

for character,trait in characters_di.items():                                                                                                              #iterating characters_di for keys and values
    character=character.title()                                                                                                                            #capitalizes the first letter of character
    for stat_title, stat in trait.items():                                                                                                                 #iterating the nested dictionary
        if stat_title == 'Ability':                                                                                                                        #if stat_title ability
            print(f'The {character} has the ability {stat}')                                                                                               #prints the corresponding chracter's ability
        elif stat_title == 'Trait':                                                                                                                        #if stat_title is trait
            print(f'The {character} is {stat}')                                                                                                            #prints the corresponding chracter's trait
        else:                                                                                                                                              #else
            print(f'The {character} has {stat} health')                                                                                                    #prints the corresponding chracter's health
    print('\n')                                                                                                                                            #prints a blank space between chracters
    
for k,v in locations_di.items():                                                                                                                           #iterating locations_di
    k=k.title()                                                                                                                                            #capitalizes the first letter of k 
    if k=='King':                                                                                                                                          #if the key value is king
        print(f'The {k} controls the battlefield in the {v}')                                                                                              #print corresponding role, and their location
    if k=='Knight':                                                                                                                                        #if the key value is knight
        print(f'The {k} protects the king in the {v}')                                                                                                     #print corresponding role, and their location
    if k=='Warrior':                                                                                                                                       #if the key value is warrior
        print(f'The {k} fights for the knight and king in the {v}')                                                                                        #print corresponding role, and their location
        
print('\n')                                                                                                                                                #blank line

for character,total_inventories in inventory_di.items():                                                                                                   #iterating the inventory_di for each character's inventory
    print(f"The {character.title()}'s inventory:")                                                                                                         #print who's inventory this is
    for inventory in total_inventories:                                                                                                                    #iterating through the list that contains the character's items
        for k_item,v in inventory.items():                                                                                                                 #iterate each item's dictionary
            if k_item=='name':                                                                                                                             #if the key value of the item dictionary is name 
                print(f'* {v}:')                                                                                                                           #print the name of the item
            else:                                                                                                                                          #if key value is not name
                k_item=k_item.title()                                                                                                                      #capitalizing the first letter of the value k_item
                v=v.title()                                                                                                                                #capitalizing the first letter of the value v
                print(f'\t {k_item}: {v}')                                                                                                                 #printing the stats of the item
        print('\n')                                                                                                                                        #blank space between item descriptions
        
for k,v in tiles_di.items():                                                                                                                               #iterating the tiles_di
        print(f'You are on {k}, {v}')                                                                                                                      #print the tile the player is on, and what the tile represent