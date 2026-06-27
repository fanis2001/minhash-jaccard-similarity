import random
import json
import time

listOfFrozensets = []
my_permutations = []
jSim = []
SigSim = []
distJSim = []
distSigSim = []
myNeighborsDictJsim = []
myNeighborsDictSigSim = []
lstAvgJSim = []
lstAvgSigSim = []
AvgJsim = 0
AvgSigSim = 0
numbOfDocumets = 0
load = 0
numPermutations = 3
ExecTimeJSim = 0
ExecTimeSigSim = 0

# my_permutations.append({5: 0, 3: 1, 1: 2, 4: 3, 2: 4, 0: 5})#gia Testing.txt
# my_permutations.append({0: 0, 5: 1, 1: 2, 2: 3, 3: 4, 4: 5})
# my_permutations.append({3: 0, 2: 1, 1: 2, 0: 3, 5: 4, 4: 5})

my_permutations.append({1: 0, 2: 1, 6: 2, 5: 3, 0: 4, 4: 5, 3: 6})  # gia paradeigma diafaneias 39 , diafaneies.txt
my_permutations.append({3: 0, 1: 1, 0: 2, 2: 3, 5: 4, 6: 5, 4: 6})
my_permutations.append({2: 0, 3: 1, 6: 2, 1: 3, 5: 4, 0: 5, 4: 6})

# STORE LIST OF DIXTIONARIES (IN JSON-FORMAT) TO FILE
json_to_file = open("./my_data.json", "w")
json.dump(my_permutations, json_to_file, indent=1)
json_to_file.close()


# print("\n=============================================================")
# print("This is the list of permutations, as is read from the input file:")
# for i in range(numPermutations):
#    print( "Permutation number", i ,"is :", permutations_from_file[i] )
# print("=============================================================\n")

def UpgradeGlobalVariable(lstOfFrozensets, numDocuments):
    global listOfFrozensets
    global numbOfDocumets

    listOfFrozensets = lstOfFrozensets
    numbOfDocumets = numDocuments

def UpgradeGlobalVariableLoad(l):
    global load
    load = l

def UpgradeGlobalVariablePermutations(per):
    global numPermutations
    numPermutations = per

def MyReadDataRoutine(nameDoc, numDocuments):
    f = open(nameDoc, "r");
    f1 = open(nameDoc, "r");
    lines = len(f1.readlines())#se periptwsh pou to numDocuments == maxDocID
    f1.close()
    frozensetList = []
    lstWordIds = []

    #Se ola ta arxeia den mas endiaferoun oi 3 prwtes grammes
    x = f.readline()
    field = x.split()
    field = list(map(int, field))
    maxDocId = field[0]
    f.readline()
    f.readline()

    line = f.readline()
    fields = line.split()
    fields.pop()
    fields = list(map(int, fields))

    currentDocId = fields[0];
    lstWordIds.append(fields[1])

    #Dimiourgia listas apo frozensets
    if (numDocuments != maxDocId):
        while (True):
            line = f.readline()

            fields = line.split()
            fields.pop()
            fields = list(map(int, fields))

            if (currentDocId == fields[0]):
                lstWordIds.append(fields[1])
            else:
                currentDocId = fields[0]

                if (currentDocId > numDocuments):
                    break

                frozensetList.append(frozenset(lstWordIds))
                lstWordIds.clear()
                lstWordIds.append(fields[1])

        if (lstWordIds):
            frozensetList.append(frozenset(lstWordIds))
            lstWordIds.clear()
    else:
        for i in range(lines - 4):
            line = f.readline()
            fields = line.split()
            fields.pop()
            fields = list(map(int, fields))

            if (currentDocId == fields[0]):
                lstWordIds.append(fields[1])
            else:
                currentDocId = fields[0]

                frozensetList.append(frozenset(lstWordIds))
                lstWordIds.clear()
                lstWordIds.append(fields[1])
        if (lstWordIds):
            frozensetList.append(frozenset(lstWordIds))
            lstWordIds.clear()
    return frozensetList

def MyJacSimWithSets(docID1, docID2):
    global listOfFrozensets
    global numbOfDocumets

    if ((1 <= docID1) and (docID1 <= numbOfDocumets) and (1 <= docID2) and (docID2 <= numbOfDocumets)):

        intersectionCounter = 0;

        for x in listOfFrozensets[docID1 - 1]:
            for y in listOfFrozensets[docID2 - 1]:
                if (x == y):
                    intersectionCounter += 1

        A = len(listOfFrozensets[docID1 - 1])
        B = len(listOfFrozensets[docID2 - 1])
        JacSim = intersectionCounter / (A + B - intersectionCounter)
    else:
        print("Invalid DocId1 and DocId2")
    return JacSim

def MyJacSimWithOrderedLists(docID1, docID2):
    global listOfFrozensets
    global numbOfDocumets

    if ((1 <= docID1) and (docID1 <= numbOfDocumets) and (1 <= docID2) and (docID2 <= numbOfDocumets)):
        wordIDs1 = sorted(listOfFrozensets[docID1 - 1])
        wordIDs2 = sorted(listOfFrozensets[docID2 - 1])

        intersectionCounter = 0;
        pos1 = 0
        pos2 = 0
        A = len(wordIDs1)
        B = len(wordIDs2)

        while (pos1 < A) and (pos2 < B):
            if (wordIDs1[pos1] == wordIDs2[pos2]):
                intersectionCounter += 1
                pos1 += 1
                pos2 += 1
            else:
                if (wordIDs1[pos1] < wordIDs2[pos2]):
                    pos1 += 1
                else:
                    pos2 += 1

        JacSim = intersectionCounter / (A + B - intersectionCounter)

    return JacSim

def create_random_hash_function(p=2 ** 33 - 355, m=2 ** 32 - 1):
    a = random.randint(1, p - 1)
    b = random.randint(0, p - 1)
    return lambda x: 1 + (((a * x + b) % p) % m)

def create_random_hash_dictionary(maxNum):
    h = create_random_hash_function()

    randomHash = {x: h(x) for x in range(maxNum)}
    myHashKeysOrderedByValues = sorted(randomHash, key=randomHash.get)
    myHash = {myHashKeysOrderedByValues[x]: x for x in range(maxNum)}

    return myHash

def MyMinHash(listOfFrozensets, k):
    M = []  # 2d pinakas opou stiles einai ta docIds kai grammes ta wordsIds
    wordList = []
    h = []
    global load

    # EBRESI MEGISTOU WORDID
    helpList = sorted(listOfFrozensets[0])
    maxNum = helpList[-1]
    for docIds in listOfFrozensets:
        wordIdsList = sorted(docIds)  # sortarismenh lista me ta wordID gia kathe docID
        m = wordIdsList[-1]
        if (maxNum < m):
            maxNum = m
    # TELOS

    # Dimiourgia tou M
    for docIds in listOfFrozensets:
        lst = [0] * maxNum
        for wordIds in docIds:
            lst[wordIds - 1] = 1
        M.append(lst)
    # Telos

    # Dimiourgia tou wordList
    for i in range(maxNum):  # apo 1 mexri 6
        listed = [0] * len(M)
        l = 0
        for lst in M:  # gia kathe sthlh
            listed[l] = lst[i]
            l += 1
        wordList.append(listed)
    # Telos

    if (load == 0):  # CREATE LIST OF NEW HASH FUNCTIONS

        for i in range(k):
            h.append(create_random_hash_dictionary(maxNum))

        SIG = [[-1 for i in range(len(listOfFrozensets))] for j in range(k)]

        # prvtos algorithmos minHash , diafaneias 39
        for row in range(len(wordList)):
            for col in range(len(wordList[row])):
                if (wordList[row][col] == 1):
                    for i in range(len(h)):
                        if (SIG[i][col] == -1):
                            SIG[i][col] = h[i][row]
                        elif (SIG[i][col] > h[i][row]):
                            SIG[i][col] = h[i][row]


    else:  # LOAD LIST OF DICTIONARIES FROM (JSON-FORMATED) FILE
        json_from_file = open("./my_data.json", "r")
        h = json.load(json_from_file)
        json_from_file.close()

        SIG = [[-1 for i in range(len(listOfFrozensets))] for j in range(len(h))]

        # prvtos algorithmos minHash , diafaneias 39
        for row in range(len(wordList)):
            for col in range(len(wordList[row])):
                if (wordList[row][col] == 1):
                    for i in range(len(h)):
                        if (SIG[i][col] == -1):
                            SIG[i][col] = h[i][str(row)]
                        elif (SIG[i][col] > h[i][str(row)]):
                            SIG[i][col] = h[i][str(row)]

    signatures = []

    #allagi grammwn-stiles kai stiles-grammes
    for i in range(len(listOfFrozensets)):
        lst = [0] * len(h)
        l = 0
        for lists in SIG:
            lst[l] = lists[i]
            l += 1
        signatures.append(lst)

    SIG = signatures
    return SIG

def MySigSim(docID1, docID2, numPermutations):
    global listOfFrozensets

    SIG = MyMinHash(listOfFrozensets, numPermutations)
    sig1 = SIG[docID1 - 1]
    sig2 = SIG[docID2 - 1]
    intersectionCounter = 0;
    pos1 = 0
    pos2 = 0
    A = len(sig1)
    B = len(sig1)
    while (pos1 < A) and (pos2 < B):
        if (sig1[pos1] == sig2[pos2]):
            intersectionCounter += 1
            pos1 += 1
            pos2 += 1
        else:
            pos1 += 1
            pos2 += 1

    SigSim = intersectionCounter / numPermutations

    return SigSim

def BruteForce(numDocuments, numNeighbors):
    global jSim
    global SigSim
    global distJSim
    global distSigSim
    global myNeighborsDictJsim
    global myNeighborsDictSigSim
    global lstAvgJSim
    global AvgJsim
    global lstAvgSigSim
    global AvgSigSim
    global numPermutations
    global ExecTimeJSim
    global ExecTimeSigSim

    startExecTimeJSim = time.perf_counter()
    # Dimiourgia Jsim
    for i in range(numDocuments - 1):
        lst = []
        for j in range(i, numDocuments - 1):
            lst.append(MyJacSimWithOrderedLists(i + 1, j + 2))
        jSim.append(lst)
    # Telos

    # Apostaseis basi Jsim
    for i in range(len(jSim)):
        counter = 1
        jSimDict = {}
        for j in range(len(jSim[i])):
            counter += 1
            jSimDict[i + counter] = 1 - jSim[i][j]
        distJSim.append(jSimDict)

    # Taksinomisi
    pos = -1
    for elements in distJSim:
        pos += 1
        sortedDict = {k: v for k, v in sorted(elements.items(), key=lambda item: item[1])}
        distJSim[pos] = sortedDict
    # telos

    # Ipologismos geitonon
    for dicts in distJSim:
        if (len(dicts) < numNeighbors - 1):
            for elements in dicts.keys():
                myDict[elements] = 1 - dicts[elements]
            myNeighborsDictJsim.append(myDict)
        counter = -1
        myDict = {}
        for elements in dicts.keys():
            counter += 1
            myDict[elements] = 1 - dicts[elements]
            if (counter == numNeighbors - 1):
                break
        myNeighborsDictJsim.append(myDict)
    endExecTimeJSim = time.perf_counter()
    ExecTimeJSim = endExecTimeJSim - startExecTimeJSim
    # telos

    for lists in myNeighborsDictJsim:
        avgPerDocId = 0
        for elements in lists.keys():
            avgPerDocId += lists[elements]
        lstAvgJSim.append(avgPerDocId / numNeighbors)

    for elements in lstAvgJSim:
        AvgJsim += elements

    AvgJsim = AvgJsim / numDocuments
    # ----------------------------------------------------------------------------------------------------SIGSIM
    startExecTimeSigSim = time.perf_counter()
    #dimiourgia SigSim
    for i in range(numDocuments - 1):
        lst1 = []
        for j in range(i, numDocuments - 1):
            lst1.append(MySigSim(i + 1, j + 2, numPermutations))
        SigSim.append(lst1)

    # APostasis basi SigSim
    for i in range(len(SigSim)):
        counter = 1
        SigDict = {}
        for j in range(len(SigSim[i])):
            counter += 1
            SigDict[i + counter] = 1 - SigSim[i][j]
        distSigSim.append(SigDict)

    # taksinomisi
    pos = -1
    for elements in distSigSim:
        pos += 1
        sortedDict = {k: v for k, v in sorted(elements.items(), key=lambda item: item[1])}
        distSigSim[pos] = sortedDict
    # telos

    # ipologismos geitonwn
    for dicts in distSigSim:
        if (len(dicts) < numNeighbors - 1):
            for elements in dicts.keys():
                myDict[elements] = 1 - dicts[elements]
            myNeighborsDictSigSim.append(myDict)
        counter = -1
        myDict = {}
        for elements in dicts.keys():
            counter += 1
            myDict[elements] = 1 - dicts[elements]
            if (counter == numNeighbors - 1):
                break
        myNeighborsDictSigSim.append(myDict)
    endExecTimeSigSim = time.perf_counter()
    ExecTimeSigSim = endExecTimeSigSim - startExecTimeSigSim
    # telos

    for lists in myNeighborsDictSigSim:
        avgPerDocId = 0
        for elements in lists.keys():
            avgPerDocId += lists[elements]
        lstAvgSigSim.append(avgPerDocId / numNeighbors)

    for elements in lstAvgSigSim:
        AvgSigSim += elements

    AvgSigSim = AvgSigSim / numDocuments

def printJSim():
    global jSim

    x = -1
    for i in range(len(jSim)):
        x += 1
        for j in range(len(jSim[i])):
            print("JSim(", i + 1, j + 2 + x, "):", jSim[i][j])

def printSigSim():
    global SigSim

    x = -1
    for i in range(len(SigSim)):
        x += 1
        for j in range(len(SigSim[i])):
            print("SigSim(", i + 1, j + 2 + x, "):", SigSim[i][j])

def printDistJSim():
    global distJSim

    print("The distances are sorted")
    for i in range(len(distJSim)):
        for j in distJSim[i].keys():
            print("DistJSim(", i + 1, j, "):", distJSim[i][j])

def printDistSigSim():
    global distSigSim

    print("The distances are sorted")
    for i in range(len(distSigSim)):
        for j in distSigSim[i].keys():
            print("DistSigSim(", i + 1, j, "):", distSigSim[i][j])

def printMyNeighborsDictJsim():
    global myNeighborsDictJsim

    for i in range(len(myNeighborsDictJsim)):
        for j in myNeighborsDictJsim[i].keys():
            print("NeighborJSim(", i + 1, j, "):", myNeighborsDictJsim[i][j])

def printMyNeighborsDictSigSim():
    global myNeighborsDictSigSim

    for i in range(len(myNeighborsDictSigSim)):
        for j in myNeighborsDictSigSim[i].keys():
            print("NeighborSigSim(", i + 1, j, "):", myNeighborsDictSigSim[i][j])

def printLstAvgJSim():
    global lstAvgJSim
    print(lstAvgJSim)
    for i in range(len(lstAvgJSim)):
        print("The AvgJsim for DocId", i, "is:", lstAvgJSim[i])

def printLstAvgSigSim():
    global lstAvgSigSim
    print(lstAvgSigSim)
    for i in range(len(lstAvgSigSim)):
        print("The AvgSigSim for DocId", i, "is:", lstAvgSigSim[i])

def printAvgJsim():
    global AvgJsim

    print("AvgJSim: ", AvgJsim)

def printAvgSigSim():
    global AvgSigSim

    print("AvgSigSim: ", AvgSigSim)

def printExecTimeJSim():
    global ExecTimeJSim

    print("Exec Time for Jaccard Sim is: ",ExecTimeJSim)

def printExecTimeSigSim():
    global ExecTimeSigSim

    print("Exec Time for Sig Sim is: ",ExecTimeSigSim)
