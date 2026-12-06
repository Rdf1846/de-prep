if __name__ == '__main__':
    N = int(input())
    empty_list = []
    for i in range(N):
        command = input()
        print(command.split())
        if command.startswith("insert"):
            ls = command.split()
            position = int(ls[1])
            integer_e = int(ls[2])
            empty_list.insert(position, integer_e)
        elif command.startswith("print"):
            print(empty_list)
        elif command.startswith("remove"):
            ls = command.split()
            integer_e = int(ls[1])
            empty_list.remove(integer_e)
        elif command.startswith("append"):
            ls = command.split()
            integer_e = int(ls[1])
            empty_list.append(integer_e)
        elif command.startswith("sort"):
            empty_list.sort()
        elif command.startswith("pop"):
            empty_list.pop(len(empty_list)-1)
        elif command.startswith("reverse"):
            empty_list = empty_list[::-1]
            
        
        