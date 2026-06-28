apple = 1
potion = 1
pie = 1

mn1hp = 50
mn2hp = 75
mn3hp = 40

mn1at = 10
mn2at = 8
mn3at = 13

mn1 = [mn1at, mn1hp]
mn2 = [mn2at, mn2hp]
mn3 = [mn3at, mn3hp]

monsters = [mn1, mn2, mn3]

import os
import random
import time
name = input("Добро пожаловать в SimpleJRPG! (Введите свой ник...) (Программа принимает только числовые значения, кроме ника) ")
health = 100
money = 200
menu = True
while menu:
    
    #Главное меню
    os.system('cls' if os.name == 'nt' else 'clear')
    print('/////ГЛАВНОЕ МЕНЮ/////')
    print('В бой! (1)')
    print('Магазин (2)')
    print('Посмотреть характеристики (3)')
    menu = False
    action = int(input("Выберите действие: "))
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Выбираем действие
    
    #Бой
    if action == 1:
        print("Вы отправились в путь...")
        monster = random.choice(monsters)
        time.sleep(1)
        print('Вы встретили монстра с атакой', monster[0], 'и здоровьем', monster[1] )
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        vsmnat = monster[0]
        vsmnhp = monster[1]
        choice = True
        print('Сражение началось!')
        while vsmnhp > 0 and health > 0 and choice:
            os.system('cls' if os.name == 'nt' else 'clear')
            print('Здоровье игрока: ', health)
            print('Здоровье монстра: ', vsmnhp)
            print()
            print("Ваши действия: ")
            choice = False
            
            #Механика боя
            
            print("Атака (1)")
            print("Инвентарь (2)")
            print('Защита (3)')
            print('Убежать с поля боя (4)')
            print()
            act = int(input('Выберите действие: '))
            
            #Атака
            if act == 1:
                os.system('cls' if os.name == 'nt' else 'clear')
                uron = random.randint(12, 15)
                vsmnhp = vsmnhp - uron
                print("Вы нанесли ", uron, " урона!")
                print("Монстр атакует!")
                health = health - vsmnat
                print("Он нанёс", vsmnat, "урона!")
                input("Продолжить...")
                choice = True
                os.system('cls' if os.name == 'nt' else 'clear')
                if vsmnhp < 0 or vsmnhp == 0:
                    print()
                    print("Вы победили!")
                    mnf = random.randint(18, 32)
                    print("Вы получили ", mnf, "денег!")
                    money = money + mnf
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    menu = True
            
            #Инвентарь
            elif act == 2:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Ваш инвентарь: ")
                print()
                print("1. Яблоки: ", apple, "(Восстанавливает 25 здоровья)")
                print("2. Пироги: ", pie, "(Восстанавливает 75 здоровья)")
                print("3. Зелье: ", potion, "(Восстанавливает 150 здоровья)")
                print()
                invz = int(input("Введите номер предмета: "))
                os.system('cls' if os.name == 'nt' else 'clear')
                if invz == 1:
                    if apple > 0:
                        health = health + 25
                        if health > 100:
                            health = 100
                        print("Монстр атакует!")
                        health = health - vsmnat
                        print("Он нанёс", vsmnat, "урона!")
                        input("Продолжить...")
                        choice = True
                    else:
                        print("У вас нет этого предмета")
                        choice = True
                elif invz == 2:
                    if pie > 0:
                        health = health + 75
                        if health > 100:
                            health = 100
                        print("Монстр атакует!")
                        health = health - vsmnat
                        print("Он нанёс", vsmnat, "урона!")
                        input("Продолжить...")
                        choice = True
                    else:
                        print("У вас нет этого предмета")
                        choice = True
                elif invz == 3:
                    if potion > 0:
                        health = health + 150
                        if health > 100:
                            health = 100
                        print("Монстр атакует!")
                        health = health - vsmnat
                        print("Он нанёс", vsmnat, "урона!")
                        input("Продолжить...")
                        choice = True
                    else:
                        print("У вас нет этого предмета")
                        choice = True
                else:
                    input("Неверно набранный символ...")
                    choice = True
                    
            
            #Защита
            elif act == 3:
                os.system('cls' if os.name == 'nt' else 'clear')
                print("Вы защищаетесь!..")
                print("Монстр атакует!")
                health = health - vsmnat / 2
                print("Он нанёс", vsmnat / 2, "урона!")
                input("Продолжить...")
                choice = True
            #Побег
            elif act == 4:
                pobeg = random.randint(1,3)
                if pobeg > 1:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("Побег удался!")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    menu = True
                else:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("Побег не удался!")
                    print("Монстр атакует!")
                    health = health - vsmnat
                    print("Он нанёс", vsmnat, "урона!")
                    input("Продолжить...")
                    choice = True
            else:                    
                os.system('cls' if os.name == 'nt' else 'clear')
                #Неверно набрано
                print("Неизвестный символ...")
                choice = True      
                time.sleep(1)
                os.system('cls' if os.name == 'nt' else 'clear')                                                                                                    
    #Магазин
    elif action == 2:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Вы пошли в магазин...")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Вещи для покупки: (У вас: ", money, "денег)")
        print()
        print("1. Яблоко - 30 золота.(Лечит 25 здоровья) ""В данный момент: ", apple)
        print("2. Пирог - 80 золота.(Лечит 75 здоровья) ""В данный момент: ", pie)
        print("3. Зелье - 160 золота.(Лечит 150 здоровья) ""В данный момент: ", potion)
        print()
        magaz = int(input("Выберите предмет: "))
        os.system('cls' if os.name == 'nt' else 'clear')
        if magaz == 1:
            if money >= 30:
                apple = apple + 1
                money = money - 30
                menu = True 
            else:
                print("Недостаточно денег")
                menu = True
        elif magaz == 2:
            if money >= 80:
                pie = pie + 1
                money = money - 80
                menu = True 
            else:
                print("Недостаточно денег")
                menu = True                                                            
        elif magaz == 3:
            if money >= 160:
                potion = potion + 1
                money = money - 160
                menu = True 
            else:
                print("Недостаточно денег")
                menu = True
        else:
            print("Неверно набранный символ")
            menu = True                                                            
    #Характеристики
    elif action == 3:
        print("Ты решил посмотреть характеристики...")
        time.sleep(1)
        print("/// Имя:", name, "///")
        print("/// Здоровье:", health, "///")
        print("/// Деньги:", money, "///")
        input("Продолжить?..")
        menu = True
        os.system('cls' if os.name == 'nt' else 'clear')
    else:
        #Неверно набрано
        print("Неизвестный символ...")
        menu = True      
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')