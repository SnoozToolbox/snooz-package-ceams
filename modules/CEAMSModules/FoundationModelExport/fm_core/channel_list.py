"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ChannelList: the channel names a target model reads, by modality.

    The model reads a channel only when its output name is in this list, with the exact same case
    (SleepFM-1 lists "CHEST", "Chest" and "chest" as three names). The list also decides the modality
    of each name.
"""
import difflib
import json


class ChannelListError(ValueError):
    """ A channel list that cannot be used, or a question it cannot answer. """


class ChannelList:
    """ The channel list of a target model, read from profile.channel_list_path.

    Parameters
    ----------
        profile: TargetProfile
            The file holds {modality: [channel names]} with exactly the modalities of the profile.
            A name may repeat inside a modality; it is kept once.
    """
    def __init__(self, profile):
        self.label = profile.label
        self.path = profile.channel_list_path
        self._modalities = tuple(profile.modalities)
        content = self._read(self.path)

        missing = [m for m in self._modalities if m not in content]
        extra = [m for m in content if m not in self._modalities]
        if missing or extra:
            details = []
            if missing:
                details.append("missing " + ", ".join(missing))
            if extra:
                details.append("unknown " + ", ".join(map(str, extra)))
            raise ChannelListError(f"The channel list of {self.label} does not have the modalities of the model "
                                   f"({'; '.join(details)}) in {self.path}.")

        self._names = {}
        self._name_sets = {}
        self._modalities_of = {}
        for modality in self._modalities:
            names = content[modality]
            if not (isinstance(names, list) and all(isinstance(n, str) and n != "" for n in names)):
                raise ChannelListError(f"The channel list of {self.label} must give a list of names "
                                       f"for {modality} in {self.path}.")
            unique = tuple(dict.fromkeys(names))
            self._names[modality] = unique
            self._name_sets[modality] = frozenset(unique)
            for name in unique:
                self._modalities_of.setdefault(name, []).append(modality)

    def _read(self, path):
        try:
            with open(path, encoding="utf-8") as file:
                content = json.load(file)
        except FileNotFoundError:
            raise ChannelListError(f"The channel list of {self.label} was not found ({path}).") from None
        except (OSError, ValueError) as error:
            raise ChannelListError(f"The channel list of {self.label} could not be read ({path}). {error}") from None
        if not isinstance(content, dict):
            raise ChannelListError(f"The channel list of {self.label} must be a JSON object of modalities ({path}).")
        return content

    @property
    def modalities(self):
        """ The modalities of the model, in the order of the profile. """
        return self._modalities

    def names(self, modality=None):
        """ The channel names of one modality, or of all the modalities when modality is None, each name once. """
        if modality is None:
            return tuple(dict.fromkeys(n for m in self._modalities for n in self._names[m]))
        self._check_modality(modality)
        return self._names[modality]

    def modalities_of(self, name):
        """ Every modality whose list holds this exact name (usually one, none for an unknown name). """
        return tuple(self._modalities_of.get(name, ()))

    def modality_of(self, name):
        """ The modality of this exact name, or None when the name is not in the list.

        Raises
        ------
            ChannelListError
                If the name is in several modalities, so its modality is not known.
        """
        modalities = self._modalities_of.get(name)
        if not modalities:
            return None
        if len(modalities) > 1:
            raise ChannelListError(f"{name!r} is in several modalities of the channel list of {self.label} "
                                   f"({', '.join(modalities)}).")
        return modalities[0]

    def is_valid_name(self, name, modality=None):
        """ True when the model reads this exact name, in this modality when one is given. """
        if modality is None:
            return name in self._modalities_of
        self._check_modality(modality)
        return name in self._name_sets[modality]

    def suggest(self, name, modality=None, count=3, cutoff=0.6):
        """ Names of the list close to a name that is not in it, to show to the user (case is ignored).

        Parameters
        ----------
            name: str
            modality: str or None
                Look only in this modality.
            count: int
                Largest number of suggestions.
            cutoff: float
                Similarity (0 to 1) that a suggestion needs.

        Returns
        -------
            list of str, the closest first, and names equally close in the order of the list
        """
        folded = {}
        for candidate in self.names(modality):
            folded.setdefault(candidate.casefold(), candidate)
        query = str(name).strip().casefold()
        scored = []
        for index, key in enumerate(folded):
            # The same tests as difflib.get_close_matches, from the cheapest to the exact similarity
            matcher = difflib.SequenceMatcher(None, key, query)
            if matcher.real_quick_ratio() >= cutoff and matcher.quick_ratio() >= cutoff:
                ratio = matcher.ratio()
                if ratio >= cutoff:
                    scored.append((-ratio, index, key))
        scored.sort()
        return [folded[key] for _, _, key in scored[:count]]

    def _check_modality(self, modality):
        if modality not in self._names:
            raise ChannelListError(f"Unknown modality {modality!r} for {self.label}. "
                                   f"The modalities are {', '.join(self._modalities)}.")
