# -*- coding: utf-8 -*-
# (C) Copyright IBM Corp. 2026.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Examples for ContextBasedRestrictionsV1
"""

import json
import os
import time
from types import SimpleNamespace
import pytest
from ibm_cloud_sdk_core import ApiException, read_external_sources
from ibm_platform_services.context_based_restrictions_v1 import *

#
# This file provides an example of how to use the Context Based Restrictions service.
#
# The following configuration properties are assumed to be defined:
# CONTEXT_BASED_RESTRICTIONS_URL=<service base url>
# CONTEXT_BASED_RESTRICTIONS_AUTH_TYPE=iam
# CONTEXT_BASED_RESTRICTIONS_APIKEY=<IAM apikey>
# CONTEXT_BASED_RESTRICTIONS_AUTH_URL=<IAM token service base URL - omit this if using the production environment>
# CONTEXT_BASED_RESTRICTIONS_TEST_ACCOUNT_ID=<the id of the account under which test CBR zones and rules are created>
# CONTEXT_BASED_RESTRICTIONS_TEST_SERVICE_NAME=<the name of the service to be associated with the test CBR rules>
# CONTEXT_BASED_RESTRICTIONS_TEST_VPC_CRN=<the CRN of the vpc instance to be associated with the test CBR rules>
# CONTEXT_BASED_RESTRICTIONS_TEST_TARGET_ACCOUNT_ID=<the id of the target account for zone assignments>
#
# These configuration properties can be exported as environment variables, or stored
# in a configuration file and then:
# export IBM_CREDENTIALS_FILE=<name of configuration file>
#
config_file = 'context_based_restrictions_v1.env'

service = None

config = SimpleNamespace(
    account_id=None,
    service_name=None,
    vpc_crn=None,
    target_account_id=None,
)

shared = SimpleNamespace(
    zone_id=None,
    zone_rev=None,
    rule_id=None,
    rule_rev=None,
    zone_assignment_id=None,
    zone_assignment_rev=None,
)


##############################################################################
# Start of Examples for Service: ContextBasedRestrictionsV1
##############################################################################
# region

@pytest.mark.skipif(
    not os.path.exists(config_file),
    reason="External configuration not available, skipping..."
)
class TestContextBasedRestrictionsV1Examples:
    """
    Example Test Class for ContextBasedRestrictionsV1
    """

    @classmethod
    def setup_class(cls):
        os.environ['IBM_CREDENTIALS_FILE'] = config_file
        global service

        # begin-common

        service = ContextBasedRestrictionsV1.new_instance()

        # end-common

        assert service is not None

        # Load the configuration
        file_config = read_external_sources(ContextBasedRestrictionsV1.DEFAULT_SERVICE_NAME)
        assert file_config is not None

        config.account_id = file_config['TEST_ACCOUNT_ID']
        config.service_name = file_config['TEST_SERVICE_NAME']
        config.vpc_crn = file_config['TEST_VPC_CRN']
        config.target_account_id = file_config['TEST_TARGET_ACCOUNT_ID']

        print('Setup complete.')

    def test_create_zone_example(self):
        """
        create_zone request example
        """
        print('\ncreate_zone() result:')

        # begin-create_zone

        addresses = [
            {
                'type': 'ipAddress',
                'value': '169.23.56.234',
            },
            {
                'type': 'ipAddress',
                'value': '3ffe:1900:fe21:4545::',
            },
            {
                'type': 'ipRange',
                'value': '169.23.22.0-169.23.22.255',
            },
            {
                'type': 'ipRange',
                'value': '3ffe:1900:fe21:4545::-3ffe:1900:fe21:6767::',
            },
            {
                'type': 'subnet',
                'value': '192.0.2.0/24',
            },
            {
                'type': 'vpc',
                'value': config.vpc_crn,
            },
            {
                'type': 'instance',
                'value': config.vpc_crn,
            },
            {
                'type': 'serviceRef',
                'ref': {
                    'account_id': config.account_id,
                    'service_name': 'cloud-object-storage',
                },
            }
        ]

        excluded = [
            {
                'type': 'ipAddress',
                'value': '169.23.22.127',
            }
        ]

        response = service.create_zone(
            name='an example of zone',
            account_id=config.account_id,
            addresses=addresses,
            description='this is an example of zone',
            excluded=excluded,
        )
        zone = response.get_result()

        print(json.dumps(zone, indent=2))

        # end-create_zone
        shared.zone_id = zone['id']

    def test_list_zones_example(self):
        """
        list_zones request example
        """
        print('\nlist_zones() result:')

        # begin-list_zones

        response = service.list_zones(
            account_id=config.account_id,
        )
        zone_list = response.get_result()

        print(json.dumps(zone_list, indent=2))

        # end-list_zones

    def test_get_zone_example(self):
        """
        get_zone request example
        """
        print('\nget_zone() result:')

        # begin-get_zone

        response = service.get_zone(
            zone_id=shared.zone_id,
        )
        zone = response.get_result()

        print(json.dumps(zone, indent=2))

        # end-get_zone

        shared.zone_rev = response.headers.get("ETag")

    def test_replace_zone_example(self):
        """
        replace_zone request example
        """
        print('\nreplace_zone() result:')

        # begin-replace_zone

        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        response = service.replace_zone(
            zone_id=shared.zone_id,
            if_match=shared.zone_rev,
            name='an example of zone',
            account_id=config.account_id,
            addresses=[address_model],
            description='this is an example of zone',
        )
        zone = response.get_result()

        print(json.dumps(zone, indent=2))

        # end-replace_zone

    def test_list_available_serviceref_targets_example(self):
        """
        list_available_serviceref_targets request example
        """
        print('\nlist_available_serviceref_targets() result:')

        # begin-list_available_serviceref_targets

        response = service.list_available_serviceref_targets()
        service_ref_target_list = response.get_result()

        print(json.dumps(service_ref_target_list, indent=2))

        # end-list_available_serviceref_targets

    def test_get_serviceref_target_example(self):
        """
        get_serviceref_target request example
        """
        print('\nget_serviceref_target() result:')

        # begin-get_serviceref_target

        service_name = "containers-kubernetes"

        response = service.get_serviceref_target(
            service_name=service_name,
        )
        service_ref_target = response.get_result()

        print(json.dumps(service_ref_target, indent=2))

        # end-get_serviceref_target

    def test_create_rule_example(self):
        """
        create_rule request example
        """
        print('\ncreate_rule() result:')

        # begin-create_rule

        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        resource_attribute_model = {
            'name': 'accountId',
            'value': config.account_id,
        }

        resource_attribute_service_name_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_model = {
            'attributes': [resource_attribute_model, resource_attribute_service_name_model],
        }

        response = service.create_rule(
            contexts=[rule_context_model],
            resources=[resource_model],
            description='this is an example of rule',
            enforcement_mode='enabled',
        )
        rule = response.get_result()

        print(json.dumps(rule, indent=2))

        # end-create_rule

        shared.rule_id = rule['id']

    def test_list_rules_example(self):
        """
        list_rules request example
        """
        print('\nlist_rules() result:')

        # begin-list_rules

        response = service.list_rules(
            account_id=config.account_id,
        )
        rule_list = response.get_result()

        print(json.dumps(rule_list, indent=2))

        # end-list_rules

    def test_get_rule_example(self):
        """
        get_rule request example
        """
        print('\nget_rule() result:')

        # begin-get_rule

        response = service.get_rule(
            rule_id=shared.rule_id,
        )
        rule = response.get_result()

        print(json.dumps(rule, indent=2))

        # end-get_rule

        shared.rule_rev = response.headers.get("ETag")

    def test_replace_rule_example(self):
        """
        replace_rule request example
        """
        print('\nreplace_rule() result:')

        # begin-replace_rule

        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        resource_attribute_model = {
            'name': 'accountId',
            'value': config.account_id,
        }

        resource_attribute_service_name_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_tag_attribute_model = {
            'name': 'tagName',
            'value': 'tagValue',
        }

        resource_model = {
            'attributes': [resource_attribute_model, resource_attribute_service_name_model],
            'tags': [resource_tag_attribute_model],
        }

        response = service.replace_rule(
            rule_id=shared.rule_id,
            if_match=shared.rule_rev,
            contexts=[rule_context_model],
            resources=[resource_model],
            description='this is an example of updated rule',
            enforcement_mode='disabled',
        )
        rule = response.get_result()

        print(json.dumps(rule, indent=2))

        # end-replace_rule

    def test_get_account_settings_example(self):
        """
        get_account_settings request example
        """
        print('\nget_account_settings() result:')

        # begin-get_account_settings

        response = service.get_account_settings(
            account_id=config.account_id,
        )
        account_settings = response.get_result()

        print(json.dumps(account_settings, indent=2))

        # end-get_account_settings

    def test_list_available_service_operations_example(self):
        """
        list_available_service_operations request example
        """
        print('\nlist_available_service_operations() result:')

        # begin-list_available_service_operations

        operations_list = service.list_available_service_operations(
            service_name='containers-kubernetes'
        ).get_result()

        print(json.dumps(operations_list, indent=2))

        # end-list_available_service_operations

    def test_delete_rule_example(self):
        """
        delete_rule request example
        """
        # begin-delete_rule

        response = service.delete_rule(
            rule_id=shared.rule_id,
        )

        print('\ndelete_rule() response status code: ', response.get_status_code())

        # end-delete_rule

    def test_create_zone_assignment_example(self):
        """
        create_zone_assignment request example
        """
        print('\ncreate_zone_assignment() result:')

        # begin-create_zone_assignment

        enterprise_target_model = {
            'type': 'Account',
            'id': config.target_account_id,
        }

        zone_spec_model = {
            'id': shared.zone_id,
        }

        response = service.create_zone_assignment(
            account_id=config.account_id,
            target=enterprise_target_model,
            zones=[zone_spec_model],
        )
        result = response.get_result()

        print(json.dumps(result, indent=2))

        # end-create_zone_assignment

        shared.zone_assignment_id = result['assignments'][0]['id']
        shared.zone_assignment_rev = response.headers.get('ETag')

    def test_list_zone_assignments_example(self):
        """
        list_zone_assignments request example
        """
        print('\nlist_zone_assignments() result:')

        # begin-list_zone_assignments

        response = service.list_zone_assignments(
            account_id=config.account_id,
            zone_id=shared.zone_id,
        )
        result = response.get_result()

        print(json.dumps(result, indent=2))

        # end-list_zone_assignments

    def test_get_zone_assignment_example(self):
        """
        get_zone_assignment request example
        """
        print('\nget_zone_assignment() result:')

        # begin-get_zone_assignment

        response = service.get_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
        )
        zone_assignment = response.get_result()

        print(json.dumps(zone_assignment, indent=2))

        # end-get_zone_assignment

    def test_patch_zone_assignment_example(self):
        """
        patch_zone_assignment request example
        """
        print('\npatch_zone_assignment() result:')

        # begin-patch_zone_assignment

        response = service.patch_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
            if_match=shared.zone_assignment_rev,
        )
        zone_assignment = response.get_result()

        print(json.dumps(zone_assignment, indent=2))

        # end-patch_zone_assignment

    def test_delete_zone_assignment_example(self):
        """
        delete_zone_assignment request example
        """
        # begin-delete_zone_assignment

        response = service.delete_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
        )

        print('\ndelete_zone_assignment() response status code: ', response.get_status_code())

        # end-delete_zone_assignment

        # Wait because the delete operation is asynchronous.
        self.wait_for_zone_assignment_to_not_exist()

    def test_delete_zone_example(self):
        """
        delete_zone request example
        """
        # begin-delete_zone

        response = service.delete_zone(
            zone_id=shared.zone_id,
        )

        print('\ndelete_zone() response status code: ', response.get_status_code())

        # end-delete_zone

    def wait_for_zone_assignment_to_not_exist(self):
        print("Waiting for zone assignment to not exist.", end="", flush=True)
        for _ in range(60):
            try:
                service.get_zone_assignment(zone_assignment_id=shared.zone_assignment_id)
            except ApiException as e:
                if e.status_code == 404:
                    return
                raise
            print(".", end="", flush=True)
            time.sleep(2)
        pytest.fail("Zone assignment was not deleted in time")


# endregion
##############################################################################
# End of Examples for Service: ContextBasedRestrictionsV1
##############################################################################
