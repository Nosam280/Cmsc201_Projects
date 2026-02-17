# File:    family_tree.py
# Author:  Mason Renzo
# Date:    12/5/25
# Section: 50
# E-mail:  mrenzo2@umbc.edu
# Description:
# This file lets create a family tree and see if people are related


import json

def create(person, dict_of_people):
    """
    :param person: person to create
    :param dict_of_people: the dictionary of people
    :return: creates a new person in the dictionary
    """
    the_same = check_for_person(person, dict_of_people)
    if not the_same:
        dict_of_people[person] = {MOTHER: NO_ONE, FATHER: NO_ONE, CHILDREN: []}
    return dict_of_people

def check_for_person(person, dict_of_people):
    """
    :param person: person to check
    :param dict_of_people: the dictionary of people
    :return: check to see if the person is in the dictionary
    """
    the_same = False
    for people in dict_of_people:
        if people == person:
            the_same = True
    return the_same

def set_parent(person, parent, mother_or_father, dict_of_people):
    """
    :param person:
    :param parent:
    :param mother_or_father:
    :param dict_of_people: the dictionary of people
    :return:
    """
    if dict_of_people[person][MOTHER] != parent and dict_of_people[person][FATHER] != parent:
        if dict_of_people[person][mother_or_father] == NO_ONE:
            dict_of_people[person][mother_or_father] = parent
            dict_of_people[parent][CHILDREN].append(person)
    else:
        print(f"{parent} is already there parent")
    return dict_of_people


def is_ancestor(ancestor, person, dict_of_people, count=0):
    """
    :param ancestor: the ancestor it is checking for
    :param person: the person to check
    :param dict_of_people: the dictionary of people
    :param count: the count of generation back
    :return: 0 if not ancestor,1 if it is father, 2 if grandfather,...
             negative if it is a mother/grandmother/..., positive if it is a father/grandfather/...
    """
    count += 1
    if person == NO_ONE:
        return 0
    person_mother = dict_of_people[person][MOTHER]
    person_father = dict_of_people[person][FATHER]
    if person_mother == NO_ONE and person_father == NO_ONE:
        return 0
    if person_mother == ancestor:
        return -count
    if person_father == ancestor:
        return count

    mother = is_ancestor(ancestor, person_mother, dict_of_people, count)
    father = is_ancestor(ancestor, person_father, dict_of_people, count)
    return mother + father


def is_descendant_or_ancestor(ancestor_descendant, person, dict_of_people, ancestor_or_descendant):
    """
    :param ancestor_descendant: either the ancestor or the descendant
    :param person: the person to check
    :param dict_of_people: the dictionary of people
    :param ancestor_or_descendant: tells if the command was ancestor or descendant
    :return: print if the person in an ancestor/descendant
    """
    in_dict1 = check_for_person(ancestor_descendant, people_dict)
    in_dict2 = check_for_person(person, people_dict)
    if in_dict1 and in_dict2:
        if ancestor_or_descendant == IS_ANCESTOR:
            count = is_ancestor(ancestor_descendant, person, dict_of_people)
            if count == 0:
                print(f"{person} is not {ancestor_descendant}'s ancestor")
            elif count == 1:
                print(f"This is {person}'s father.")
            elif count == -1:
                print(f"This is {person}'s mother.")
            elif abs(count) >= 2:
                great_list = []
                for i in range(abs(count) - 2):
                    great_list.append("great")
                great_list.append("grandparent")
                print(f"This is {person}'s {"-".join(great_list)}.")
        elif ancestor_or_descendant == IS_DESCENDANT:
            count = is_ancestor(person, ancestor_descendant, dict_of_people)
            if count == 0:
                print(f"{ancestor_descendant} is not a descendant of {person}")
            elif count == 1:
                print(f"This is {ancestor_descendant}'s father.")
            elif count == -1:
                print(f"This is {ancestor_descendant}'s mother.")
            elif abs(count) >= 2:
                great_list = []
                for i in range(abs(count) - 2):
                    great_list.append("great")
                great_list.append("grandparent")
                print(f"This is {ancestor_descendant}'s {"-".join(great_list)}.")

def display_person (person, dict_of_people):
    """
    :param person: the person to display
    :param dict_of_people: the dictionary of people
    :return: display a person, their parents and children
    """
    print(person)
    print(f"\tMother: {dict_of_people[person][MOTHER]}, Father: {dict_of_people[person][FATHER]}")
    print(f"\tChildren: {', '.join(dict_of_people[person][CHILDREN])}")


def display_people(dict_of_people):
    """
    :param dict_of_people: the dictionary of people
    :return: display all the people created
    """
    for person in dict_of_people:
        display_person(person, dict_of_people)


def save_file(filename, dict_of_people):
    """
    :param filename: the file name
    :param dict_of_people: the dictionary of people
    :return: creates a file and saves the dictionary of people
    """
    with open(filename, 'w') as file:
        file.write(json.dumps(dict_of_people))


def load_file(filename, dict_of_people):
    """
    :param filename: the file name
    :param dict_of_people: the dictionary of people
    :return: load a file into the dictionary
    """
    with open(filename, 'r') as file:
        dict_of_people = json.loads(file.read())
    return dict_of_people


def ancestors_in_to_dict(person, dict_of_people, dict_of_ancestors, count=0):
    """
    :param person: the person to check
    :param dict_of_people: the dictionary of people
    :param dict_of_ancestors:
    :param count: the count of generations back
    :return: a dictionary of the ancestors
    """
    if person == NO_ONE:
        return dict_of_ancestors

    count += 1
    mother = dict_of_people[person][MOTHER]
    father = dict_of_people[person][FATHER]

    if mother != NO_ONE:
        dict_of_ancestors[mother] = count
        ancestors_in_to_dict(mother, dict_of_people, dict_of_ancestors, count)

    if father != NO_ONE:
        dict_of_ancestors[father] = count
        ancestors_in_to_dict(father, dict_of_people, dict_of_ancestors, count)

    return dict_of_ancestors


def cousin_degree(n):
    """
    :param n: number
    :return: a sufix with the number
    """
    if n == 1:
        return "first"
    elif n == 2:
        return "second"
    elif n == 3:
        return "third"
    elif n % 10 == 1:
        if n == 11:
            suffix = "th"
        else:
            suffix = "st"
    elif n % 10 == 2:
        if n == 12:
            suffix = "th"
        else:
            suffix = "nd"
    elif n % 10 == 3:
        if n == 13:
            suffix = "th"
        else:
            suffix = "nd"
    else:
        suffix = "th"
    return str(n) + suffix

def is_cousin(person1, person2,  dict_of_people):
    """
    :param person1: the first person to check
    :param person2: the second person to check
    :param dict_of_people: the dictionary of people
    :return: if they are a cousin and what kind of cousin they are
    """
    person1_ancestor = ancestors_in_to_dict(person1, dict_of_people, {})
    person2_ancestor = ancestors_in_to_dict(person2, dict_of_people, {})
    closest_ancestor = ""
    for p1 in person1_ancestor:
        for p2 in person2_ancestor:
            if p1 == p2:
                if closest_ancestor == "" or person1_ancestor[closest_ancestor] > person1_ancestor[p1]:
                    closest_ancestor = p1

    if person1_ancestor[closest_ancestor] >= person2_ancestor[closest_ancestor]:
        min_relation = person2_ancestor[closest_ancestor]
    else:
        min_relation = person1_ancestor[closest_ancestor]

    # they are siblings / aunt-uncle / parent-child, not cousins.
    if min_relation <= 1:
        print("They are not cousins.")
        return
    removed = abs(person1_ancestor[closest_ancestor] - person2_ancestor[closest_ancestor])
    relation = f"{cousin_degree(min_relation - 1)} cousins"
    if removed > 0:
        if removed == 1:
            removed_str = "once removed"
        elif removed == 2:
            removed_str = "twice removed"
        else:
            removed_str = f"{removed} times removed"
        relation = f"{relation}, {removed_str}"
    print(f"{person1} and {person2} are {relation}.")


MOTHER = "mother"
FATHER = "father"
CHILDREN = "children"
NO_ONE = "NO-ONE"
EXIT_STING = "exit"
CREATE = "create"
SET_MOTHER = "set-mother"
SET_FATHER = "set-father"
IS_ANCESTOR = "is-ancestor"
IS_DESCENDANT = "is-descendant"
DISPLAY_PERSON = "display-person"
DISPLAY_PEOPLE = "display-people"
SAVE = "save"
LOAD = 'load'
IS_COUSIN = "is-cousin"


if __name__ == "__main__":
    people_dict = {}
    command = input(">> ")
    while command != EXIT_STING:
        command_split = command.split()
        if command_split:
            if command_split[0] == CREATE:
                people_dict = create(command_split[1], people_dict)
            elif command_split[0] == SAVE:
                save_file(command_split[1], people_dict)
            elif command_split[0] == LOAD:
                people_dict = load_file(command_split[1], people_dict)
            elif command_split[0] == DISPLAY_PEOPLE:
                display_people(people_dict)
            elif command_split[0] == IS_ANCESTOR or command_split[0] == IS_DESCENDANT:
                is_descendant_or_ancestor(command_split[1], command_split[2], people_dict, command_split[0])
            elif command_split[0] == IS_COUSIN:
                is_cousin(command_split[1], command_split[2], people_dict)
            else:
                in_dict = check_for_person(command_split[1], people_dict)
                if in_dict:
                    if command_split[0] == SET_MOTHER:
                        people_dict = set_parent(command_split[1], command_split[2], MOTHER, people_dict)
                    elif command_split[0] == SET_FATHER:
                        people_dict = set_parent(command_split[1], command_split[2], FATHER, people_dict)
                    elif command_split[0] == DISPLAY_PERSON:
                        display_person(command_split[1], people_dict)
                else:
                    print(f"{command_split[1]} is not in the list.")
        command = input(">> ")
