"""API description of this add-on, read by ta_core."""
ADDON = "TA-nextron_thor_cloud_for_splunk"
ROOT = "ta_nextron_thor_cloud_for_splunk"
STREAMS = {'nextron_thor_cloud_scans': {'sourcetype': 'thor:cloud',
                              'spec': {'handler': 'thor',
                                       'headers': {'Authorization': '{api_token}'},
                                       'time': 'time'}}}
