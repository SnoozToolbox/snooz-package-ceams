"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    fm_core turns the signals of a recording into the input file of a foundation model.

    Plain Python, with no Qt and no Snooz import, so it runs and is tested without the application.
    Everything that belongs to one model is in its target profile (targets/), and the rest is shared
    by every model.

    The modules of this package import each other only with relative imports: Snooz imports the package
    as CEAMSModules.FoundationModelExport.fm_core and the tests import it as fm_core.
"""
