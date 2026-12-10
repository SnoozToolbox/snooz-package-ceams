"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    TSVValidatorMaster
    This module validates TSV files by checking their encoding and structure.
    It checks if the files are UTF-8 encoded and if they contain the expected columns and data types.
"""
from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
import os
from CEAMSModules.PSGReader.annotation_check import check_tsv_file
DEBUG = False

class TSVValidatorMaster(SciNode):
    """
    This module validates TSV files by checking their encoding and structure.
    It checks if the files are UTF-8 encoded and if they contain the expected columns and data types.

    Parameters
    ----------
        files: input TSV files
            A list of TSV files to be validated.
        log_path: the directory where the validation logs will be saved
        

    Returns
    -------
        output_logs: the validation logs in a text file saved in the specified directory
        
    """
    def __init__(self, **kwargs):
        """ Initialize module TSVValidatorMaster """
        super().__init__(**kwargs)
        if DEBUG: print('TSVValidatorMaster.__init__')

         # The iteration over a list of files is not complete yet
        self.is_done = False
        # Allow iteration over a list of files
        self.is_master = True
        # Input plugs
        InputPlug('files',self)
        InputPlug('log_path',self)

        # Output plugs
        OutputPlug('output_logs',self)
        
    
    def compute(self, files, log_path):
        """
   
        This module validates TSV files by checking their encoding and structure.
        It checks if the files are UTF-8 encoded and if they contain the expected columns and data types.

        Parameters
        ----------
            files: input TSV files
                A list of TSV files to be validated.
            log_path: the directory where the validation logs will be saved
            

        Returns
        -------
            output_logs: the validation logs in a text file saved in the specified directory
                

        Raises (To be added)
        ------
            NodeInputException
                If any of the input parameters have invalid types or missing keys.
            NodeRuntimeException
                If an error occurs during the execution of the function.
        """
        if DEBUG: print('TSVValidatorMaster.compute')
        # Check if the input is valid. This is done by checking the type of the input.
        # If the input is not valid, raise a NodeInputException. This will stop the process
        # Clear the cache (usefull for the second run)
        self.clear_cache() # It  makes the cache=None    

        if files == '' or files is None or len(files) == 0:
            raise NodeInputException(self.identifier, "files", \
                "TSV Validator input files parameter must be set.")
        
        # The number of files: the progress of the run and its log ("1 of 7 files")
        self.iteration_count = len(files)
        filename = files[self._iteration_counter]

        # Set the iteration_identifier in case there is a problem during the process.
        # This will be used to identify the problematic file.
        self.iteration_identifier = filename

        if self._iteration_counter + 1 >= len(files):
            self.is_done = True

        if filename is not None:
            # Generate log file path
            base_name = os.path.basename(filename)
            name_without_ext = os.path.splitext(base_name)[0]
            log_file_path = os.path.join(log_path, f"{name_without_ext}_validation_log.txt")

            # The checks are shared with the "Input Files" step of the tools (PSGReader/annotation_check.py)
            result = check_tsv_file(filename)
            errors = result['format'] + result['stages']
            if not result['utf8']:
                with open(log_file_path, 'w', encoding='utf-8') as log_file:
                    for error in errors:
                        log_file.write(error + '\n')
                return False

            # Write log file
            with open(log_file_path, 'w', encoding='utf-8') as log_file:
                if errors:
                    log_file.write("Validation failed. Issues found:\n")
                    for idx, error in enumerate(errors):
                        log_file.write(f"{idx+1}: {error}\n")
                else:
                    log_file.write("Validation successful. No issues found.")

        return {
            'output_logs': None
        }