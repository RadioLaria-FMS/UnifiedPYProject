try:
    import subprocess
    import sys
    import os

    print("==========================")
    print("        PYTERMINAL ")
    print("==========================")

    while True:

        os.system("")

        print("Available commands: \n")
        print("1. Greeting")
        print("2. Add 2 Number")
        print("3. Celcious to Farenhiet")
        print("4. Curcle area finder")
        print("5. Find large number from three number")
        print("6. Odd and even finder")
        print("7. Number add till your range")
        print("8. Number add till your range squared")
        print("9. Number add till your range your powered")
        print("10. Leap year finder")
        print("11. Word multiplier")
        print("12. Word multiplier advanced")
        print("13. Prime number finder")
        print("14. Find large number from your range")
        print("15. Find divisible numbers from your range")
        print("16. Number multiplier till your range")
        print("17. ")
        print("18. ")
        print("19. ")
        print("20. ")
        print("21. ")
        print("22. ")
        print("23. ")
        print("24. ")
        print("25. ")
        print("100. About this all")
        print("171. Exit")
        print("121. ?????????")


        choice = input("\nSelect operation: ")

        print()

        if choice == "1":
            subprocess.run([sys.executable, "apps/greeting.py"])

        elif choice == "2":
            subprocess.run([sys.executable, "apps/2numadd.py"])
        
        elif choice == "3":
            subprocess.run([sys.executable, "apps/celtofer.py"])

        elif choice == "4":
            subprocess.run([sys.executable, "apps/curclearea.py"])

        elif choice == "5":
            subprocess.run([sys.executable, "apps/largefrom3.py"])

        elif choice == "6":
            subprocess.run([sys.executable, "apps/odevn.py"])

        elif choice == "7":
            subprocess.run([sys.executable, "apps/tilladd.py"])

        elif choice == "8":
            subprocess.run([sys.executable, "apps/tilladd2.py"])

        elif choice == "9":
            subprocess.run([sys.executable, "apps/tilladdn.py"])

        elif choice == "10":
            subprocess.run([sys.executable, "apps/lepcount.py"])

        elif choice == "11":
            subprocess.run([sys.executable, "apps/wdmul.py"])

        elif choice == "12":
            subprocess.run([sys.executable, "apps/wdmula.py"])
            
        elif choice == "13":
            subprocess.run([sys.executable, "apps/primefind.py"])

        elif choice == "14":
            subprocess.run([sys.executable, "apps/largefromrng.py"])

        elif choice == "15":
            subprocess.run([sys.executable, "apps/divisiblenum.py"])

        elif choice == "16":
            subprocess.run([sys.executable, "apps/nummult.py"])

        elif choice == "17":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "18":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "19":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "20":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "21":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "22":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "23":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "24":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "25":
            subprocess.run([sys.executable, "apps/"])

        elif choice == "100":
            subprocess.run([sys.executable, "apps/about.py"])

        elif choice == "121":
            subprocess.run([sys.executable, "apps/test.py"])                

        elif choice == "171":
            print("Shutting down...See you next...")

            break

        else:
            print("Oops,invalid option maybe!We're working on it...\n")
except:
    print("Something went wrong, try again!")

finally:
    print("Execution end...")
