import sys
import os
import argparse
import re

#sys.path.append( os.path.dirname(__file__) + "\\..\\common")
sys.path.append( os.path.dirname(__file__) + "/../common")

from readfile import SantasListReader
from debugprint import DebugPrinter

class CabRainbowConnection :

#  DEFAULT_FILE =  os.path.dirname(__file__) + "\\input2.txt"
  DEFAULT_FILE =  os.path.dirname(__file__) + "/input2.txt"

  RAINBOW = 'roygbvroygbv'


  def processArguments( self ) :
    # parse the input, if any
    parser = argparse.ArgumentParser(description=f'AOC2026 Puzzle Day 2')
    parser.add_argument("-i", "--input", help="Input File if not default", action='store', default=self.DEFAULT_FILE )
    parser.add_argument("-v", "--verbose", help="Print verbose test output", action='store_true', default=True )

    args = parser.parse_args()

    DebugPrinter.verbose = args.verbose

    # process the input file
    self.steps = SantasListReader.readInput( args.input, castToInt = False )[0]
    self.prev = 'r'
    self.total_distance = 0

    ################

  def follow_directions( self ):
      self.prev = 'r'
      self.distance = 0
      for x in self.steps :
          # definitely abusing guarenteed valid input
          m = re.search( self.prev + '.*?' + x, self.RAINBOW ).group()
          self.distance += len(m) - 1
          self.prev = x


  ###############
  def main(self) :
      self.processArguments()
      self.follow_directions()
      print( "Traveled " + str( self.distance ) )

#######
if __name__ == "__main__":
  c = CabRainbowConnection()
  c.main()