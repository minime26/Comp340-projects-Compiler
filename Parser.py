'''
File name: Parser.py
Description: Accepts a list from Lexar -> returns the root node of the created tree.

'''

class TreeNode:
    def __init__(self, value):
        self.value = value[0]
        self.left = None
        self.right = None
        self.token = value[1]


def set_prec(value):

    cp = 0

    if value == '-' or value == '+':
        cp = 1
    elif value == '*' or value == '/':
        cp = 2
    else:
        cp = 0

    return cp




# 1*3+2
def parser(sc,pre=0):

    rt = None

    if not sc: return None     #return if empty

    if len(sc) == 1:        #return sc if 1 element
        a = TreeNode(sc[0])
        return a

    if len(sc) > 1:            #1+3-1 -> root=(+) | r.left=(1) | r.right=(3-1)

        b = TreeNode(sc[1])
        c = TreeNode(sc[0])

        cp = set_prec(b.value)     #set current precedence


        if pre < cp:    # if last is less than current: proceed as normal
            rt = b
            b.left = c
            b.right = parser(sc[2:], cp)        # (1 * 3) b = *

            if len(sc[3:]) > 0 and pre == 0:                 # check if its the first run or not
                new = sc[3:]
                e = TreeNode(new[0]) # +


                e.left = rt                      # (1 * 3) +
                rt = e
                e.right = parser(new[1:], 0)



        else:           #otherwise, push the first digit up

            return c


        return rt
    return None