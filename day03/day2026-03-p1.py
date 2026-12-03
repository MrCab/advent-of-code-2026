import sys
import os
import argparse
import re

#sys.path.append( os.path.dirname(__file__) + "\\..\\common")
sys.path.append( os.path.dirname(__file__) + "/../common")

from readfile import SantasListReader
from debugprint import DebugPrinter

class CabSquareFinder :

#  DEFAULT_FILE =  os.path.dirname(__file__) + "\\input3.txt"
  DEFAULT_FILE =  os.path.dirname(__file__) + "/input3.txt"

  RAINBOW = 'roygbvroygbv'


  def processArguments( self ) :
    # parse the input, if any
    parser = argparse.ArgumentParser(description=f'AOC2026 Puzzle Day 3')
    parser.add_argument("-i", "--input", help="Input File if not default", action='store', default=self.DEFAULT_FILE )
    parser.add_argument("-v", "--verbose", help="Print verbose test output", action='store_true', default=True )

    args = parser.parse_args()

    DebugPrinter.verbose = args.verbose

    # process the input file
    self.lines = SantasListReader.readInput( args.input, castToInt = False )
    self.MAX_X = len( self.lines[0] )
    self.MAX_Y = len( self.lines )
    self.TREE = '#'

    ################
  def square_finder_1e( self ) :
    count = 0
    i = 0
    while i < self.MAX_Y :
        j = 0
        while j < self.MAX_X :
            n = 1
            if self.lines[ i ][ j ] == self.TREE :
                while ( j + n ) < self.MAX_X and ( i + n ) < self.MAX_Y :
                    if self.is_square( j, i, n ) :
                        count += 1
                    n += 1
            j += 1
        i += 1
    return count

  '''Finds out if there is a top left corner at x,y with side-length n'''
  def is_square( self, x, y, n ) :
    # this error check really belongs here even if square finder 1e does it too
    if ( x + n ) < self.MAX_X and ( y + n ) < self.MAX_Y :
      return self.TREE == self.lines[ y ][ x ] == self.lines[ y ][ x + n ] == self.lines[ y + n ][ x ] == self.lines[ y + n ][ x + n ]
    else:
      return False
    
  ###############
  def main(self) :
    self.processArguments()
    print( self.square_finder_1e() )

#######
if __name__ == "__main__":
  c = CabSquareFinder()
  c.main()