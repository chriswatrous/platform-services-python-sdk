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
Integration Tests for ContextBasedRestrictionsV1
"""

import os
import time
from types import SimpleNamespace
import uuid

import pytest
from ibm_cloud_sdk_core import ApiException, read_external_sources
from ibm_platform_services.context_based_restrictions_v1 import ContextBasedRestrictionsV1

config_filename = 'context_based_restrictions_v1.env'
service = None

# Config loaded during the test setup
config = SimpleNamespace(
    test_account_id=None,
    service_name=None,
    target_account_id=None,
)

# Data shared between test cases
shared = SimpleNamespace(
    zone_id=None,
    zone_rev=None,
    rule_id=None,
    rule_rev=None,
    zone_assignment_id=None,
    zone_assignment_rev=None,
)

NONEXISTENT_ID = "1234567890abcdef1234567890abcdef"
INVALID_ID = "this_is_an_invalid_id"


@pytest.mark.skipif(not os.path.exists(config_filename), reason="External configuration not available, skipping...")
class TestContextBasedRestrictionsV1:
    """
    Integration Test Class for ContextBasedRestrictionsV1
    """

    @staticmethod
    def setup_class():
        os.environ['IBM_CREDENTIALS_FILE'] = config_filename

        global service
        service = ContextBasedRestrictionsV1.new_instance()
        assert service is not None
        service.enable_retries()

        file_config = read_external_sources(ContextBasedRestrictionsV1.DEFAULT_SERVICE_NAME)
        assert file_config is not None

        config.test_account_id = file_config['TEST_ACCOUNT_ID']
        config.service_name = file_config['TEST_SERVICE_NAME']
        config.target_account_id = file_config['TEST_TARGET_ACCOUNT_ID']

        print('Setup complete.')

    def test_create_zone(self):
        ip_address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        service_ref_address_model = {
            'type': 'serviceRef',
            'ref': {
                'account_id': config.test_account_id,
                'service_name': 'containers-kubernetes',
                'location': 'dal',
            },
        }

        create_zone_response = service.create_zone(
            name='SDK TEST - an example of zone',
            account_id=config.test_account_id,
            addresses=[ip_address_model, service_ref_address_model],
            description='SDK TEST - this is an example of zone',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert create_zone_response.get_status_code() == 201
        zone = create_zone_response.get_result()
        assert zone is not None
        shared.zone_id = zone['id']

    def test_create_zone_with_duplicated_name_error(self):
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        with pytest.raises(ApiException, match="409"):
            service.create_zone(
                name='SDK TEST - an example of zone',
                account_id=config.test_account_id,
                addresses=[address_model],
                description='SDK TEST - this is an example of zone',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_create_zone_with_invalid_ip_address_format_error(self):
        address_model = {
            'type': 'ipAddress',
            'value': '16.923.562.34',
        }
        with pytest.raises(ApiException, match="400"):
            service.create_zone(
                name='SDK TEST - an example of zone',
                account_id=config.test_account_id,
                addresses=[address_model],
                description='SDK TEST - this is an example of zone',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_zones(self):
        list_zones_response = service.list_zones(
            account_id=config.test_account_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert list_zones_response.get_status_code() == 200
        zone_list = list_zones_response.get_result()
        assert zone_list is not None

    def test_list_zones_with_invalid_account_id_parameter_error(self):
        with pytest.raises(ApiException, match="400"):
            service.list_zones(
                account_id=INVALID_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_get_zone(self):
        get_zone_response = service.get_zone(
            zone_id=shared.zone_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert get_zone_response.get_status_code() == 200
        zone = get_zone_response.get_result()
        assert zone is not None
        shared.zone_rev = get_zone_response.headers.get('ETag')

    def test_get_zone_with_zone_not_found_error(self):
        with pytest.raises(ApiException, match="404"):
            service.get_zone(
                zone_id=NONEXISTENT_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_replace_zone(self):
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        replace_zone_response = service.replace_zone(
            zone_id=shared.zone_id,
            if_match=shared.zone_rev,
            name='SDK TEST - an example of updated zone',
            account_id=config.test_account_id,
            addresses=[address_model],
            description='SDK TEST - this is an example of updated zone',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert replace_zone_response.get_status_code() == 200
        zone = replace_zone_response.get_result()
        assert zone is not None

    def test_replace_zone_update_zone_with_zone_not_found_error(self):
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        with pytest.raises(ApiException, match="404"):
            service.replace_zone(
                zone_id=NONEXISTENT_ID,
                if_match=shared.zone_rev,
                name='SDK TEST - an example of updated zone',
                account_id=config.test_account_id,
                addresses=[address_model],
                description='SDK TEST - this is an example of updated zone',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_replace_zone_update_zone_with_invalid_if_match_parameter_error(self):
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        with pytest.raises(ApiException, match="412"):
            service.replace_zone(
                zone_id=shared.zone_id,
                if_match="abc",
                name='SDK TEST - an example of updated zone',
                account_id=config.test_account_id,
                addresses=[address_model],
                description='SDK TEST - this is an example of updated zone',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_available_serviceref_targets(self):
        list_available_serviceref_targets_response = service.list_available_serviceref_targets(
            type='all',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert list_available_serviceref_targets_response.get_status_code() == 200
        service_ref_target_list = list_available_serviceref_targets_response.get_result()
        assert service_ref_target_list is not None

    def test_list_available_serviceref_targets_list_with_invalid_type_parameter_error(self):
        with pytest.raises(ApiException, match="400"):
            service.list_available_serviceref_targets(
                type='invalid-type',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_get_serviceref_target(self):
        response = service.get_serviceref_target(
            service_name='containers-kubernetes',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        service_ref_target = response.get_result()
        assert service_ref_target is not None

    def test_get_serviceref_target_with_service_name_not_found_error(self):
        with pytest.raises(ApiException, match="404"):
            service.get_serviceref_target(
                service_name='invalid-service-name',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_create_rule(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
        }

        create_rule_response = service.create_rule(
            contexts=[rule_context_model],
            resources=[resource_model],
            description='SDK TEST - this is an example of rule',
            enforcement_mode='enabled',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert create_rule_response.get_status_code() == 201
        rule = create_rule_response.get_result()
        assert rule is not None
        shared.rule_id = rule['id']

    def test_create_rule_with_api_types(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': 'containers-kubernetes',
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
        }

        api_type_model = {'api_type_id': 'crn:v1:bluemix:public:containers-kubernetes::::api-type:management'}

        operations_model = {'api_types': [api_type_model]}

        create_rule_response = service.create_rule(
            contexts=[rule_context_model],
            resources=[resource_model],
            operations=operations_model,
            description='SDK TEST - this is an example of rule',
            enforcement_mode='enabled',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert create_rule_response.get_status_code() == 201
        rule = create_rule_response.get_result()
        assert rule is not None

        # cleanup
        delete_rule_response = service.delete_rule(
            rule_id=rule['id'],
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert delete_rule_response.get_status_code() == 204

    def test_create_rule_with_service_not_cbr_enabled_error(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': "cbr-not-enabled",
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
        }

        with pytest.raises(ApiException, match="400"):
            service.create_rule(
                contexts=[rule_context_model],
                resources=[resource_model],
                description='SDK TEST - this is an example of rule',
                enforcement_mode='enabled',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_rules(self):
        list_rules_response = service.list_rules(
            account_id=config.test_account_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert list_rules_response.get_status_code() == 200
        rule_list = list_rules_response.get_result()
        assert rule_list is not None

    def list_rules_with_missing_required_account_id_parameter_error(self):
        with pytest.raises(ApiException, match="404"):
            service.list_rules(
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def list_rules_with_invalid_account_id_parameter_error(self):
        with pytest.raises(ApiException, match="400"):
            service.list_rules(
                account_id=INVALID_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_rule_with_service_group_id(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_group_id_resource_attribute_model = {
            'name': 'service_group_id',
            'value': 'IAM',
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_group_id_resource_attribute_model],
        }

        create_rule_response = service.create_rule(
            contexts=[rule_context_model],
            resources=[resource_model],
            description='SDK TEST - this is an example of rule with a service group id',
            enforcement_mode='enabled',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert create_rule_response.get_status_code() == 201
        rule = create_rule_response.get_result()
        assert rule is not None

        list_rules_response = service.list_rules(
            account_id=config.test_account_id,
            service_group_id='IAM',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert list_rules_response.get_status_code() == 200
        rule_list = list_rules_response.get_result()
        assert rule_list is not None
        assert rule_list['count'] == 1
        assert rule_list['rules'][0].get('id') == rule['id']

        delete_rule_response = service.delete_rule(
            rule_id=rule['id'],
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert delete_rule_response.get_status_code() == 204

    def test_get_rule(self):
        get_rule_response = service.get_rule(
            rule_id=shared.rule_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert get_rule_response.get_status_code() == 200
        rule = get_rule_response.get_result()
        assert rule is not None
        shared.rule_rev = get_rule_response.headers.get("ETag")

    def test_get_rule_with_rule_not_found_error(self):
        with pytest.raises(ApiException, match="404"):
            service.get_rule(
                rule_id=NONEXISTENT_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_replace_rule(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_tag_attribute_model = {
            'name': 'tagName',
            'value': 'tagValue',
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
            'tags': [resource_tag_attribute_model],
        }

        replace_rule_response = service.replace_rule(
            rule_id=shared.rule_id,
            if_match=shared.rule_rev,
            contexts=[rule_context_model],
            resources=[resource_model],
            description='SDK TEST - this is an example of updated rule',
            enforcement_mode='disabled',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert replace_rule_response.get_status_code() == 200
        rule = replace_rule_response.get_result()
        assert rule is not None

    def test_replace_rule_update_rule_with_rule_not_found_error(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_tag_attribute_model = {
            'name': 'tagName',
            'value': 'tagValue',
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
            'tags': [resource_tag_attribute_model],
        }

        with pytest.raises(ApiException, match="404"):
            service.replace_rule(
                rule_id=NONEXISTENT_ID,
                if_match=shared.rule_rev,
                contexts=[rule_context_model],
                resources=[resource_model],
                description='SDK TEST - this is an example of updated rule',
                enforcement_mode='disabled',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_replace_rule_update_rule_with_invalid_if_match_parameter_error(self):
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': shared.zone_id,
        }

        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }

        account_id_resource_attribute_model = {
            'name': 'accountId',
            'value': config.test_account_id,
        }

        service_name_resource_attribute_model = {
            'name': 'serviceName',
            'value': config.service_name,
        }

        resource_tag_attribute_model = {
            'name': 'tagName',
            'value': 'tagValue',
        }

        resource_model = {
            'attributes': [account_id_resource_attribute_model, service_name_resource_attribute_model],
            'tags': [resource_tag_attribute_model],
        }

        with pytest.raises(ApiException, match="412"):
            service.replace_rule(
                rule_id=shared.rule_id,
                if_match="abc",
                contexts=[rule_context_model],
                resources=[resource_model],
                description='SDK TEST - this is an example of updated rule',
                enforcement_mode='disabled',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_get_account_settings(self):
        get_account_settings_response = service.get_account_settings(
            account_id=config.test_account_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert get_account_settings_response.get_status_code() == 200
        account_settings = get_account_settings_response.get_result()
        assert account_settings is not None

    def test_get_account_settings_with_invalid_account_id_parameter(self):
        with pytest.raises(ApiException, match="400"):
            service.get_account_settings(
                account_id=INVALID_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_available_service_operations_with_service_name(self):
        response = service.list_available_service_operations(
            service_name='containers-kubernetes',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        operations_list = response.get_result()
        assert operations_list is not None
        for api_type in operations_list['api_types']:
            assert api_type != ""

    def test_list_available_service_operations_with_service_group(self):
        response = service.list_available_service_operations(
            service_group_id='IAM',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        operations_list = response.get_result()
        assert operations_list is not None
        for api_type in operations_list['api_types']:
            assert api_type != ""

    def test_list_available_service_operations_with_resource_type(self):
        response = service.list_available_service_operations(
            service_name='iam-access-management',
            resource_type='customRole',
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        operations_list = response.get_result()
        assert operations_list is not None
        for api_type in operations_list['api_types']:
            assert api_type != ""

    def test_list_available_service_operations_with_mutual_exclusion_error(self):
        with pytest.raises(ApiException, match="400"):
            service.list_available_service_operations(
                service_name='iam-access-management',
                service_group_id='IAM',
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_delete_rule(self):
        delete_rule_response = service.delete_rule(
            rule_id=shared.rule_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert delete_rule_response.get_status_code() == 204

    def test_delete_rule_with_rule_not_found_error(self):
        with pytest.raises(ApiException, match="404"):
            service.delete_rule(
                rule_id=NONEXISTENT_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_create_zone_assignment(self):
        enterprise_target_model = {
            'type': 'Account',
            'id': config.target_account_id,
        }

        zone_spec_model = {
            'id': shared.zone_id,
        }

        response = service.create_zone_assignment(
            account_id=config.test_account_id,
            target=enterprise_target_model,
            zones=[zone_spec_model],
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 201
        result = response.get_result()
        assert type(result) is dict
        assert len(result['assignments']) == 1
        shared.zone_assignment_id = result['assignments'][0]['id']
        shared.zone_assignment_rev = response.headers.get('ETag')

    def test_list_zone_assignments(self):
        response = service.list_zone_assignments(
            account_id=config.test_account_id,
            zone_id=shared.zone_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        result = response.get_result()
        assert type(result) is dict
        assignment_ids = [assignment['id'] for assignment in result['assignments']]
        assert assignment_ids == [shared.zone_assignment_id]

    def test_get_zone_assignment(self):
        response = service.get_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        assignment = response.get_result()
        assert type(assignment) is dict
        assert assignment['id'] == shared.zone_assignment_id

    def test_patch_zone_assignment(self):
        response = service.patch_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
            if_match=shared.zone_assignment_rev,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200
        assignment = response.get_result()
        assert type(assignment) is dict
        assert assignment['id'] == shared.zone_assignment_id

    def test_delete_zone_assignment(self):
        response = service.delete_zone_assignment(
            zone_assignment_id=shared.zone_assignment_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert response.get_status_code() == 200

        # Wait because the delete operation is asynchronous.
        wait_for_zone_assignment_to_not_exist()

    def test_create_zone_assignment_with_nonexistent_account_id_error(self):
        enterprise_target_model = {
            'type': 'Account',
            'id': config.target_account_id,
        }

        zone_spec_model = {
            'id': shared.zone_id,
        }

        with pytest.raises(ApiException, match="403"):
            service.create_zone_assignment(
                account_id=NONEXISTENT_ID,
                target=enterprise_target_model,
                zones=[zone_spec_model],
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_list_zone_assignments_with_invalid_account_id_parameter_error(self):
        with pytest.raises(ApiException, match="400"):
            service.list_zone_assignments(
                account_id=INVALID_ID,
                zone_id=shared.zone_id,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_get_zone_assignment_with_invalid_assignment_id_error(self):
        with pytest.raises(ApiException, match="400"):
            service.get_zone_assignment(
                zone_assignment_id=INVALID_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_patch_zone_assignment_with_invalid_assignment_id_error(self):
        with pytest.raises(ApiException, match="400"):
            service.patch_zone_assignment(
                zone_assignment_id=INVALID_ID,
                if_match="test",
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_delete_zone_assignment_with_invalid_assignment_id_error(self):
        with pytest.raises(ApiException, match="400"):
            service.delete_zone_assignment(
                zone_assignment_id=INVALID_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )

    def test_delete_zone(self):
        delete_zone_response = service.delete_zone(
            zone_id=shared.zone_id,
            x_correlation_id=getTransactionID(),
            transaction_id=getTransactionID(),
        )

        assert delete_zone_response.get_status_code() == 204

    def test_delete_zone_with_zone_not_found_error(self):
        with pytest.raises(ApiException, match="404"):
            service.delete_zone(
                zone_id=NONEXISTENT_ID,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )


def getTransactionID():
    return "sdk-test-" + str(uuid.uuid4())


def wait_for_zone_assignment_to_not_exist():
    for _ in range(60):
        try:
            service.get_zone_assignment(
                zone_assignment_id=shared.zone_assignment_id,
                x_correlation_id=getTransactionID(),
                transaction_id=getTransactionID(),
            )
        except ApiException as e:
            if e.status_code == 404:
                return
            raise
        time.sleep(2)
    pytest.fail("Zone assignment was not deleted in time")
