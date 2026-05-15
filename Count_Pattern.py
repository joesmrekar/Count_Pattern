def main():  



    count = 0
    pattern= 'patt'
    arr=['ffafsadasdfmda;dmsa;dsoa;fnewlkwdnkwqnd', 'patt', 'fhnalsdnsal', 'patt', 'fjoaflasdlasdowqroqnld', 'patt']
    #enter your code here
    print(arr.count('patt'))
    for item in arr:
        if item == pattern:
            count += 1

    print("patt", "appears", count, "times.")
    return (count ) #everything in the loop has to be indented!!!!!!!!!
  

main() 