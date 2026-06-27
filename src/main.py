from similarity import *
import similarity

nameDoc = str(input("Give me the name of txt file: "))
numDocuments = int(input("Give me the number of documents to read: "))

while(True):
    print("----------------------------------------------------------------------------")
    print("1)MyReadDataRoutine")
    print("2)MyJacSimWithSets")
    print("3)MyJacSimWithOrderedLists")
    print("4)create_random_hash_dictionary")
    print("5)MyMinHash")
    print("6)MySigSim")
    print("7)BruteForce")
    print("8)Change txt file")
    print("9)change number of documents")
    print("10)Exit")

    selection = str(input("Select 1-10:"))
    print("----------------------------------------------------------------------------")

    if(selection == "10"):
        break

    elif(selection == "1"):
        listOfFrozensets = MyReadDataRoutine(nameDoc,numDocuments)
        UpgradeGlobalVariable(listOfFrozensets,numDocuments)
        x = str(input("Do you want to print the list of frozensets(y/n)?"))
        if(x == "y"):
            print(listOfFrozensets)

    elif(selection == "2"):
        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets,numDocuments)
        print("Input the value of DocId1 & DocId2:")
        DocId1, DocId2 = map(int, input().split())

        jSimWithSets = MyJacSimWithSets(DocId1,DocId2)
        print("Jaccard Similarity(with sets) = ",jSimWithSets)

    elif(selection == "3"):
        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
        print("Input the value of DocId1 & DocId2:")
        DocId1, DocId2 = map(int, input().split())

        jSimWithOrderedLists = MyJacSimWithOrderedLists(DocId1,DocId2)
        print("Jaccard Similarity(with ordered lists) = ",jSimWithOrderedLists)


    elif(selection == "4"):
        x = int(input("Give me the max number: "))
        hash = create_random_hash_dictionary(x)
        print("Your ordered hash function is:",hash)

    elif(selection == "5"):
        load = int(input("Do you want to load your hash function(load = 0) or do you want to creat random hash functions(load = 1)?Type 0 or 1: "))

        permutations = 0
        if(load == 0):
            permutations = int(input("How much permutations do you want?"))

        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets,numDocuments)
        UpgradeGlobalVariableLoad(load)
        SIG = MyMinHash(listOfFrozensets,permutations)

        print("Your signatures are: ",SIG)

    elif(selection == "6"):
        load = int(input("Do you want to load your hash function(load = 0) or do you want to creat random hash functions(load = 1)?Type 0 or 1: "))

        permutations = 3
        if (load == 0):
            permutations = int(input("How much permutations do you want?"))

        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
        UpgradeGlobalVariableLoad(load)

        print("Input the value of DocId1 & DocId2:")
        DocId1, DocId2 = map(int, input().split())

        SigSim = MySigSim(DocId1,DocId2,permutations)

        print("Sig Similarity: ",SigSim)

    elif(selection == "7"):
        load = int(input("Do you want to load your hash function(load = 0) or do you want to creat random hash functions(load = 1)?Type 0 or 1: "))

        permutations = 3
        if (load == 0):
            permutations = int(input("How much permutations do you want?"))

        neighbors = int(input("Give me the number of neighbors:"))

        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
        UpgradeGlobalVariableLoad(load)
        UpgradeGlobalVariablePermutations(permutations)

        BruteForce(numDocuments,neighbors)

        while(True):
            print("----------------------------------------------------------------------------")
            print("1)JSim")
            print("2)SigSim")
            print("3)DistJSim")
            print("4)DistSigSim")
            print("5)MyNeighborsDictJsim")
            print("6)MyNeighborsDictSigSim")
            print("7)printLstAvgJSim")
            print("8)printLstAvgSigSim")
            print("9)printAvgJsim")
            print("10)printAvgSigSim")
            print("11)printExecTimeJSim")
            print("12)printExecTimeSigSim")
            print("13)Exit")

            sel = str(input("Select 1-13:"))
            print("----------------------------------------------------------------------------")

            if(sel == "13"):
                break
            elif(sel == "1"):
                printJSim()
            elif(sel == "2"):
                printSigSim()
            elif(sel == "3"):
                printDistJSim()
            elif(sel == "4"):
                printDistSigSim()
            elif(sel == "5"):
                printMyNeighborsDictJsim()
            elif(sel == "6"):
                printMyNeighborsDictSigSim()
            elif(sel == "7"):
                printLstAvgJSim()
            elif(sel == "8"):
                printLstAvgSigSim()
            elif (sel == "9"):
                printAvgJsim()
            elif (sel == "10"):
                printAvgSigSim()
            elif (sel == "11"):
                printExecTimeJSim()
            elif (sel == "12"):
                printExecTimeSigSim()

    elif(selection == "8"):
        nameDoc = str(input("Give me new txt name:"))
        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
        x = str(input("Do you want to print the list of frozensets(y/n)?"))
        if (x == "y"):
            print(listOfFrozensets)

    elif(selection == "9"):
        numDocuments = int(input("Give me the new number of documents to read: "))
        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
        listOfFrozensets = MyReadDataRoutine(nameDoc, numDocuments)
        UpgradeGlobalVariable(listOfFrozensets, numDocuments)
