try:
    from functools import reduce
except ImportError:
    pass  # we're on Python 2 => ok
import re

from spec2scl import settings


class Specfile(object):

    def __init__(self, specfile):
        if not isinstance(specfile, str):
            self.specfile = ''.join(specfile)
        else:
            self.specfile = specfile

        self.sections = self.split_sections()

    def split_sections(self):
        """TODO: Implement this function"""
        # Split the specfile into sections based on % directives
        sections = []
        lines = self.specfile.split('\n')
        current_section_name = None
        current_section_lines = []
    
        for line in lines:
            # Check if line starts a new section (% followed by word characters)
            section_match = re.match(r'^%([a-zA-Z_][a-zA-Z0-9_]*)', line)
            if section_match:
                # Save the previous section if it exists
                if current_section_name is not None or current_section_lines:
                    section_content = '\n'.join(current_section_lines)
                    sections.append((current_section_name, section_content))
            
                # Start new section
                current_section_name = section_match.group(1)
                current_section_lines = [line]
            else:
                # Add line to current section
                current_section_lines.append(line)
    
        # Don't forget the last section
        if current_section_name is not None or current_section_lines:
            section_content = '\n'.join(current_section_lines)
            sections.append((current_section_name, section_content))
    
        return sections

    def __contains__(self, what):
        return reduce(lambda x, y: x or (what in y[1]), self.sections, False)

    def __str__(self):
        # in tests (maybe in reality, too), we may have an empty header, which will result in
        # putting unnecessary newlines on top => leave out empty sections from joining
        return '\n\n'.join([section for section in list(zip(*self.sections))[1] if section])
