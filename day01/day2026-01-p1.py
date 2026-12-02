import sys
import os
import argparse

#sys.path.append( os.path.dirname(__file__) + "\\..\\common")
sys.path.append( os.path.dirname(__file__) + "/../common")

from readfile import SantasListReader
from debugprint import DebugPrinter

class CabPartOdometer :

  DEFAULT_FILE =  os.path.dirname(__file__) + "\\input1.txt"
  DEFAULT_FILE =  os.path.dirname(__file__) + "/input1.txt"

  def processArguments( self ) :
    # parse the input, if any
    parser = argparse.ArgumentParser(description=f'AOC2026 Puzzle Day 1')
    parser.add_argument("-i", "--input", help="Input File if not default", action='store', default=self.DEFAULT_FILE )
    parser.add_argument("-v", "--verbose", help="Print verbose test output", action='store_true', default=True )

    args = parser.parse_args()

    DebugPrinter.verbose = args.verbose

    # process the input file
    self.lines = SantasListReader.readInput( args.input, castToInt = True )

###################

  def count_parts( self ) :
    self.counter = {}
    for l in self.lines :
      if ( l in self.counter ) :
        self.counter[l] = self.counter[l] + 1
      else :
        self.counter[l] = 1

################

  def find_most_parts( self ) :
    most = sorted( self.counter, key = self.counter.get, reverse = True)
    return most[0] * most[1] * most[2]

  # yes I could just redo the above and reduce code but this is a 2 liner
  def find_least_parts( self ) :
    most = sorted( self.counter, key = self.counter.get, reverse = False)
    return most[0] * most[1] * most[2]


###############
  def main(self) :
    self.processArguments()
    self.count_parts()
    print( self.find_most_parts() )
    print ( "most ^^ least vv")
    print( self.find_least_parts() )


#######
if __name__ == "__main__":
  c = CabPartOdometer()
  c.main()