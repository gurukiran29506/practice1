import sys

if len(sys.argv)==4:
    script_name=sys.argv[0]
    product=sys.argv[1]
    price=float(sys.argv[2])
    stock=int(sys.argv[3])

else:
    print("product Name:",product)
    print("price:",price)
    print("stock:",stock)
    