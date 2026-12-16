"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    StatisticalComplexityDoc
    Description of the columns of the cohort report written by the
    StatisticalComplexity module.

    The dictionary returned by _get_doc is used twice :
        - to write the "_info" file next to the cohort report, so the user
          knows what each column means;
        - to order the columns of the cohort report, so the report and the
          "_info" file always describe the same columns in the same order.
"""
import csv

from CEAMSModules.LempZivComplexity.LempZivComplexityDoc import excel_column_name


def write_doc_file(filepath):
    """ Write the description of each column of the cohort report.

    Each line of the file holds the letter of the column (as shown in Excel),
    the name of the column and its description.
    """
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        docwriter = csv.writer(csvfile, delimiter='\t')
        doc = _get_doc()
        for i, (k, v) in enumerate(doc.items()):
            row_name = excel_column_name(i+1)
            docwriter.writerow([row_name, k, v])


def _get_doc():
    """ Return the columns of the cohort report and their description. """
    return \
    {
        'filename' : 'PSG filename',
        'id1' : 'subject identification',
        'channel' : 'The label of the channel, the values are computed channel by channel.',
        'sample_rate' : 'The sampling rate (Hz) of the channel.',
        'epoch_length_sec' : 'The length in sec of the epochs on which the values are computed.',
        'embedding_dimension' : 'D, the number of samples of an ordinal pattern (Bandt & Pompe 2002). '\
            'There are D! possible patterns.',
        'embedding_delay' : 'tau, the number of samples between two samples of an ordinal pattern.',
        'embedding_delay_ms' : 'The embedding delay in ms (tau / sample_rate).',
        'n_patterns_per_epoch' : 'The number of ordinal patterns in an epoch : '\
            'number of samples - (D - 1) * tau.',
        'n_possible_patterns' : 'The number of possible ordinal patterns, D!. The distribution '\
            'is reliable when n_patterns_per_epoch > 5 * n_possible_patterns.',
        'n_epochs_total' : 'The number of epochs extracted from the selected sleep stages or annotations.',
        'n_epochs_kept' : 'The number of epochs analysed for this channel : epochs without '\
            'artefact where the channel is not flat (n_epochs_total - n_epochs_rejected - n_epochs_flat).',
        'n_epochs_rejected' : 'The number of epochs rejected for all the channels because they contain '\
            'an artefact (excluded event) or a flat signal on all the channels.',
        'n_epochs_flat' : 'The number of epochs excluded for this channel only because the channel '\
            'is flat (constant) during the epoch, ex. disconnected electrode. The permutation entropy '\
            'and the statistical complexity of a constant signal are not defined.',
        'average_pe' : 'The mean of the normalized permutation entropy over the analysed epochs '\
            '(0 : a few patterns dominate, 1 : all the patterns are equally frequent).',
        'std_pe' : 'The standard deviation of the normalized permutation entropy over the analysed epochs.',
        'median_pe' : 'The median of the normalized permutation entropy over the analysed epochs.',
        'min_pe' : 'The minimum normalized permutation entropy over the analysed epochs.',
        'max_pe' : 'The maximum normalized permutation entropy over the analysed epochs.',
        'average_sc' : 'The mean of the statistical complexity (Jensen-Shannon, Rosso et al. 2007) '\
            'over the analysed epochs (0 for a completely regular or a completely random signal).',
        'std_sc' : 'The standard deviation of the statistical complexity over the analysed epochs.',
        'median_sc' : 'The median of the statistical complexity over the analysed epochs.',
        'min_sc' : 'The minimum statistical complexity over the analysed epochs.',
        'max_sc' : 'The maximum statistical complexity over the analysed epochs.',
    }
