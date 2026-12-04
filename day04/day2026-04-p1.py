import sys
import os
import argparse
import re

sys.path.append( os.path.dirname(__file__) + "\\..\\common")
#sys.path.append( os.path.dirname(__file__) + "/../common")

from readfile import SantasListReader
from debugprint import DebugPrinter

class CabCSSodukoSolverMemorialClass :

  DEFAULT_FILE =  os.path.dirname(__file__) + "\\input04.txt"
#  DEFAULT_FILE =  os.path.dirname(__file__) + "/input04.txt"

#  DEFAULT_FILE =   os.path.dirname(__file__) + "/sample3-1.txt" #returns 6
#  DEFAULT_FILE =   os.path.dirname(__file__) + "/sample3-2.txt" #returns 5

  DEFAULT_INSTRUCTION = 'b'

  def processArguments( self ) :
    # parse the input, if any
    parser = argparse.ArgumentParser(description=f'AOC2026 Puzzle Day 4')
    parser.add_argument("-i", "--input", help="Input File if not default", action='store', default=self.DEFAULT_FILE )
    parser.add_argument("-v", "--verbose", help="Print verbose test output", action='store_true', default=True )

    args = parser.parse_args()

    DebugPrinter.verbose = True

    # process the input file
    self.lines = SantasListReader.readInput( args.input, castToInt = False )

    ################
  def stringSlicer( self, line ) :
    
    i = 0
    while i < len( line ) :
      reg = self.isSlice( line, i+1 )
      if reg != None :
        return reg
      i+= 1
    DebugPrinter.debugPrint( "Shouldn't be here" )
    return None
    ################

  def isSlice( self, line, n ) :

    # split into many strings
    splits = [line[i:i+n] for i in range(0, len(line), n)]
    reg = ""
    for j in range (0,n) :
      wordle = []
      for i in range (0,len(splits) ) :
        if  j < len(splits[i]) and ( not ( splits[i][j] in wordle ) ) and splits[i][j] != '?' :
          wordle.append( splits[i][j] )
      if len(wordle) > 1 :
        # we're not going to match
        return None
      elif len( wordle ) == 0 :
        reg += ( CabCSSodukoSolverMemorialClass.DEFAULT_INSTRUCTION )
      else :
        reg += ( wordle[0] )
    DebugPrinter.debugPrint( "DEBUG " + str(n) + " : "  + reg + " for " + line ) 
    return reg
      

  ###############
  def main(self) :
    self.processArguments()

    count = 0
    #for line in self.lines :
    #  count += len( self.stringSlicer( line ) )
    #print ( count )
    bigLine = "".join(self.lines )
    count = len( self.stringSlicer( bigLine ) )
    print(count)

#######
if __name__ == "__main__":
  c = CabCSSodukoSolverMemorialClass()
  c.main()