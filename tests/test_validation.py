import pytest

from mars_rover.validation import InvalidCommandError, validate_commands


def test_rover_be_002_1_s1_only_allowed_characters_pass():
    # GIVEN sequences made only of L, R and M
    sequences = ["L", "R", "M", "LMR", "LMLMLMLMM"]

    # WHEN each is validated
    results = [validate_commands(sequence) for sequence in sequences]

    # THEN every sequence is accepted unchanged
    assert results == sequences


def test_rover_be_002_1_s2_unsupported_character_is_rejected():
    # GIVEN a sequence containing the unsupported character X
    sequence = "LMXRM"

    # WHEN it is validated
    with pytest.raises(ValueError) as exc:
        validate_commands(sequence)

    # THEN validation fails and identifies X as the first invalid character
    assert "'X'" in str(exc.value)


def test_rover_be_002_1_s3_lowercase_characters_are_rejected():
    # GIVEN a sequence in lowercase
    sequence = "lmlm"

    # WHEN it is validated
    with pytest.raises(ValueError) as exc:
        validate_commands(sequence)

    # THEN validation fails and identifies l as invalid
    assert "'l'" in str(exc.value)


def test_rover_be_002_1_s4_digits_and_inner_whitespace_are_rejected():
    # GIVEN sequences containing a digit and an internal space
    cases = {"M2M": "'2'", "LM M": "' '"}

    for sequence, expected in cases.items():
        # WHEN each is validated
        with pytest.raises(ValueError) as exc:
            validate_commands(sequence)

        # THEN validation fails on the offending character
        assert expected in str(exc.value)


def test_rover_be_002_2_s1_invalid_input_raises_invalid_command_error():
    # GIVEN the sequence LMXRM
    sequence = "LMXRM"

    # WHEN parsing/validation is attempted
    with pytest.raises(InvalidCommandError) as exc:
        validate_commands(sequence)

    # THEN a typed error is raised and it is a ValidationError subclass
    assert isinstance(exc.value, ValueError)
    assert "Invalid command 'X'" in str(exc.value)


def test_rover_be_002_2_s2_validation_stops_at_the_first_invalid_character():
    # GIVEN a sequence with several invalid characters
    sequence = "MXMZ"

    # WHEN it is validated
    with pytest.raises(InvalidCommandError) as exc:
        validate_commands(sequence)

    # THEN the error identifies the first invalid character only
    assert "'X'" in str(exc.value)
    assert "'Z'" not in str(exc.value)


def test_rover_be_002_3_s1_zero_length_sequence_is_rejected():
    # GIVEN an empty command string
    sequence = ""

    # WHEN it is validated
    with pytest.raises(InvalidCommandError) as exc:
        validate_commands(sequence)

    # THEN an error states the sequence must not be empty
    assert "must not be empty" in str(exc.value)


def test_rover_be_002_3_s2_whitespace_only_sequence_is_rejected_as_empty():
    # GIVEN a command string with only whitespace
    sequence = "   "

    # WHEN it is validated
    with pytest.raises(InvalidCommandError) as exc:
        validate_commands(sequence)

    # THEN the same empty-sequence error is raised
    assert "must not be empty" in str(exc.value)
