import re

class SantasListReader :

  @staticmethod
  def readInput( fileName, reg = None, castToInt = False ) :
    lines = []
    with open( fileName, 'r') as foo :
      lines = foo.readlines()
      lines = [ l.strip() for l in lines ]

      # optionally split on a regex
      if reg != None :
        lines = [ l.split( reg ) for l in lines ]

      if castToInt :
        lines = [ (int)(l) for l in lines ]

    return lines
