"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    FoundationModelExport
    TODO CLASS DESCRIPTION
"""
from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

DEBUG = False

class FoundationModelExport(SciNode):
    """
    TODO CLASS DESCRIPTION

    Parameters
    ----------
        filename: TODO TYPE
            TODO DESCRIPTION
        signals: TODO TYPE
            TODO DESCRIPTION
        sleep_stages: TODO TYPE
            TODO DESCRIPTION
        events: TODO TYPE
            TODO DESCRIPTION
        options: TODO TYPE
            TODO DESCRIPTION
        output_dir: TODO TYPE
            TODO DESCRIPTION
        target_model: TODO TYPE
            TODO DESCRIPTION
        

    Returns
    -------
        report: TODO TYPE
            TODO DESCRIPTION
        
    """
    def __init__(self, **kwargs):
        """ Initialize module FoundationModelExport """
        super().__init__(**kwargs)
        if DEBUG: print('FoundationModelExport.__init__')

        # Input plugs
        InputPlug('filename',self)
        InputPlug('signals',self)
        InputPlug('sleep_stages',self)
        InputPlug('events',self)
        InputPlug('options',self)
        InputPlug('output_dir',self)
        InputPlug('target_model',self)
        

        # Output plugs
        OutputPlug('report',self)
        

        # Init module variables
        self.this_is_an_example_you_can_delete_it = 0

        # A master module allows the process to be reexcuted multiple time.
        # For exemple, this is useful when the process must be repeated over multiple
        # files. When the master module is done, ie when all the files were process, 
        # The compute function must set self.is_done = True
        # There can only be 1 master module per process.
        self._is_master = False 
    
    def compute(self, filename,signals,sleep_stages,events,options,output_dir,target_model):
        """
        TODO DESCRIPTION

        Parameters
        ----------
            filename: TODO TYPE
                TODO DESCRIPTION
            signals: TODO TYPE
                TODO DESCRIPTION
            sleep_stages: TODO TYPE
                TODO DESCRIPTION
            events: TODO TYPE
                TODO DESCRIPTION
            options: TODO TYPE
                TODO DESCRIPTION
            output_dir: TODO TYPE
                TODO DESCRIPTION
            target_model: TODO TYPE
                TODO DESCRIPTION
            

        Returns
        -------
            report: TODO TYPE
                TODO DESCRIPTION
            

        Raises
        ------
            NodeInputException
                If any of the input parameters have invalid types or missing keys.
            NodeRuntimeException
                If an error occurs during the execution of the function.
        """

        # Code examples

        # Raise NodeInputException if the an input is wrong. This type of
        # exception will stop the process with the error message given in parameter.
        # raise NodeInputException(self.identifier, "my_input", \
        #        f"FoundationModelExport this input is wrong.")

        # Raise NodeRuntimeException if there is a critical error during runtime. 
        # This will usually be a user error, a file that can't be read due to security reason,
        # a parameter that is out of bound, etc. This exception will stop and skip the current
        # process but will not stop the followin iterations if a master node is not done.
        # Once the master node is completed, a dialog will appear to show all NodeRuntimeException
        # to the user.
        #
        # Set the iteration_identifier if this module is a master node.
        # This will be used to identify the problematic iteration if a runtime exception occurs
        # in any module during this process. For example, a master node that reads one file at a 
        # could set the identifier to the name of the file.
        # self.iteration_identifier = current_filename
        #
        # Iteration count and counter are used to show a progress bar in percent.
        # Update these when creating a master node to properly show the progress 
        # for each iteration. This is optional and can be ignored but it's a good practice
        # to do for your users.
        #self.iteration_count = the total amout of iteration to make
        #self.iteration_counter = the current iteration number

        #
        # Raise the runtime exception
        # Give each error that a user can meet its hint, the "What to do" shown with the message
        # in the window at the end of the run, the log and the file list. Write it where the cause
        # is known, and leave it out otherwise (see "Errors of a module" in ui_design_guideline.md).
        # The argument hint needs a version of Snooz after 1.1.0.
        # raise NodeRuntimeException(self.identifier, "files", \
        #        f"Some file could not be open.", \
        #        hint="Close the file if it is open in another program, then run the tool again.")

        #
        #

        # Write to the cache to use the data in the resultTab
        # cache = {}
        # cache['this_is_a_key'] = 42
        # self._cache_manager.write_mem_cache(self.identifier, cache)

        # Log message for the Logs tab
        self._log_manager.log(self.identifier, "This module does nothing.")

        return {
            'report': None
        }