import import_declare_test

import sys

from splunklib import modularinput as smi
from helper_nextron_thor_cloud_scans import stream_events, validate_input


class NEXTRON_THOR_CLOUD_SCANS(smi.Script):
    def __init__(self):
        super(NEXTRON_THOR_CLOUD_SCANS, self).__init__()

    def get_scheme(self):
        scheme = smi.Scheme('nextron_thor_cloud_scans')
        scheme.description = 'Scan logs'
        scheme.use_external_validation = True
        scheme.streaming_mode_xml = True
        scheme.use_single_instance = False

        scheme.add_argument(
            smi.Argument(
                'name',
                title='Name',
                description='Name',
                required_on_create=True
            )
        )
        scheme.add_argument(
            smi.Argument(
                'account',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'lookback_hours',
                required_on_create=True,
            )
        )
        return scheme

    def validate_input(self, definition: smi.ValidationDefinition):
        return validate_input(definition)

    def stream_events(self, inputs: smi.InputDefinition, ew: smi.EventWriter):
        return stream_events(inputs, ew)


if __name__ == '__main__':
    exit_code = NEXTRON_THOR_CLOUD_SCANS().run(sys.argv)
    sys.exit(exit_code)