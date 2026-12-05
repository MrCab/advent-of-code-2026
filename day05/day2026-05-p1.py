import sys
import os
import argparse
import re

sys.path.append( os.path.dirname(__file__) + "\\..\\common")
#sys.path.append( os.path.dirname(__file__) + "/../common")

from readfile import SantasListReader
from debugprint import DebugPrinter


ELF_DAY = "05"

class CabTree :
  def __init__( self, value, layer ) :
    self.value = value
    self.operations = {}
    self.layer = layer


class CabFancyKetchup :

  DEFAULT_FILE =  os.path.dirname(__file__) + "\\input%s.txt" % ( ELF_DAY )
#  DEFAULT_FILE =  os.path.dirname(__file__) + "/input%s.txt" % ( ELF_DAY )

#  DEFAULT_FILE =   os.path.dirname(__file__) + "\\sample%s-1.txt"  % ( ELF_DAY )
#  DEFAULT_FILE =   os.path.dirname(__file__) + "/sample%S-2.txt"  % ( ELF_DAY )

  MAX_BUTTONS = 0
  MAX_DAMAGE = 9999

  def processArguments( self ) :
    # parse the input, if any
    parser = argparse.ArgumentParser(description="AOC2026 Puzzle Day %s" % ( ELF_DAY ))
    parser.add_argument("-i", "--input", help="Input File if not default", action='store', default=self.DEFAULT_FILE )
    parser.add_argument("-v", "--verbose", help="Print verbose test output", action='store_true', default=True )

    args = parser.parse_args()

    DebugPrinter.verbose = True

    # process the input file
    self.lines = SantasListReader.readInput( args.input, reg = ' ', castToInt = False )
    self.buttons = [ i[1:-1] for i in self.lines[0] ]
    ##############


  def buttonPushMemeGuy( self, node ) :
    if CabFancyKetchup.MAX_BUTTONS == 0 or node.layer < CabFancyKetchup.MAX_BUTTONS :

      for op in self.buttons :
        value = node.value
        # Do operation
        if op == "oct" :
          value = str( oct( int( value ) ) )[2:]
        elif op == "bksp" :
          value = value[:-1]
          if value == "" :
            value = '0'
        elif op[0] == '*' :
          a = int(value )
          b = int(op[1])
          value = a * b
          value = str( value )
#          value = str( ( (int)value * int(op[1]) ) )
        elif op[0] == '/' :
          a = int(value )
          b = int(op[1])
          value = a // b
          value = str( value )
#          value = str( ( (int)value // int(op[1]) ) )
        elif len(op) == 4 : # must be A->B
          value = value.replace( op[0], op[3])
        else :
          value = str( int( value + op ) )

        if int( value ) > CabFancyKetchup.MAX_DAMAGE :
          value = node.value
        elif value in self.allNumbers :
          pass
        else :
          self.allNumbers.add( value )
          # call operations on children
          oak = CabTree( value, node.layer + 1 )
          oak = self.buttonPushMemeGuy( oak )
          node.operations[ op ] = oak
      # done for each button
    # if node depth > 3

    return node

  ###############

  def sumOfAllPossibilities( self, node ) :
    results = self.getAllResults( node )
    answer = 0
    for num in results :
      answer += num
    return answer # > 17812

###########

  def getAllResults( self, node ) :
    results = set()
    results.add( int( node.value ) )

    for op in node.operations :
      r = self.getAllResults( node.operations[op] )
      results = results.union( r )

    return results

  ###############
  def main(self) :
    self.processArguments()
    sys.setrecursionlimit( 20000 )
    oak = CabTree( "0", 0 )
    self.allNumbers = set( { '0' } )
    oak = self.buttonPushMemeGuy( oak )
    print( self.sumOfAllPossibilities( oak ) )

#######
if __name__ == "__main__":
  c = CabFancyKetchup()
  c.main()