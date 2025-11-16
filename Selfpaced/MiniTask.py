def check_if_even_odd(list):
    try:
        for i in range(0, len(list)):
            if list[i] % 2 ==0:
                print(list[i], "this is even")
            else:
                print(list[i],"this is odd")
    except Exception as e:
        print(f"This is an error : {str(e)}")


list=[8,717,16,12,1,19]
result=check_if_even_odd(list)