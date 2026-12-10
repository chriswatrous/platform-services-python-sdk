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

from ibm_cloud_sdk_core import *
import os
import pytest
from ibm_platform_services.context_based_restrictions_v1 import *

# Config file name
config_file = 'context_based_restrictions_v1.env'


class TestContextBasedRestrictionsV1:
    """
    Integration Test Class for ContextBasedRestrictionsV1
    """

    @classmethod
    def setup_class(cls):
        if os.path.exists(config_file):
            os.environ['IBM_CREDENTIALS_FILE'] = config_file

            cls.context_based_restrictions_service = ContextBasedRestrictionsV1.new_instance()
            assert cls.context_based_restrictions_service is not None

            cls.config = read_external_sources(ContextBasedRestrictionsV1.DEFAULT_SERVICE_NAME)
            assert cls.config is not None

            cls.context_based_restrictions_service.enable_retries()

        print('Setup complete.')

    needscredentials = pytest.mark.skipif(
        not os.path.exists(config_file), reason="External configuration not available, skipping..."
    )

    @needscredentials
    def test_create_zone(self):
        # Construct a dict representation of a AddressIPAddress model
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        response = self.context_based_restrictions_service.create_zone(
            name='an example of zone',
            account_id='12ab34cd56ef78ab90cd12ef34ab56cd',
            addresses=[address_model],
            description='this is an example of zone',
            excluded=[address_model],
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 201
        zone = response.get_result()
        assert zone is not None

    @needscredentials
    def test_list_zones(self):
        response = self.context_based_restrictions_service.list_zones(
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            name='testString',
            sort='testString',
            limit=1,
            start='testString',
            view='summary',
            sharing='local',
        )

        assert response.get_status_code() == 200
        zone_list = response.get_result()
        assert zone_list is not None

    @needscredentials
    def test_list_zones_with_pager(self):
        all_results = []

        # Test get_next().
        pager = ZonesPager(
            client=self.context_based_restrictions_service,
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            name='testString',
            sort='testString',
            limit=10,
            view='summary',
            sharing='local',
        )
        while pager.has_next():
            next_page = pager.get_next()
            assert next_page is not None
            all_results.extend(next_page)

        # Test get_all().
        pager = ZonesPager(
            client=self.context_based_restrictions_service,
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            name='testString',
            sort='testString',
            limit=10,
            view='summary',
            sharing='local',
        )
        all_items = pager.get_all()
        assert all_items is not None

        assert len(all_results) == len(all_items)
        print(f'\nlist_zones() returned a total of {len(all_results)} items(s) using ZonesPager.')

    @needscredentials
    def test_get_zone(self):
        response = self.context_based_restrictions_service.get_zone(
            zone_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        zone = response.get_result()
        assert zone is not None

    @needscredentials
    def test_replace_zone(self):
        # Construct a dict representation of a AddressIPAddress model
        address_model = {
            'type': 'ipAddress',
            'value': '169.23.56.234',
        }

        response = self.context_based_restrictions_service.replace_zone(
            zone_id='testString',
            if_match='testString',
            name='an example of zone',
            account_id='12ab34cd56ef78ab90cd12ef34ab56cd',
            addresses=[address_model],
            description='this is an example of zone',
            excluded=[address_model],
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        zone = response.get_result()
        assert zone is not None

    @needscredentials
    def test_list_available_serviceref_targets(self):
        response = self.context_based_restrictions_service.list_available_serviceref_targets(
            x_correlation_id='testString',
            transaction_id='testString',
            type='all',
        )

        assert response.get_status_code() == 200
        service_ref_target_list = response.get_result()
        assert service_ref_target_list is not None

    @needscredentials
    def test_get_serviceref_target(self):
        response = self.context_based_restrictions_service.get_serviceref_target(
            service_name='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        service_ref_target = response.get_result()
        assert service_ref_target is not None

    @needscredentials
    def test_create_rule(self):
        # Construct a dict representation of a RuleContextAttribute model
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': '65810ac762004f22ac19f8f8edf70a34',
        }
        # Construct a dict representation of a RuleContext model
        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }
        # Construct a dict representation of a ResourceAttribute model
        resource_attribute_model = {
            'name': 'accountId',
            'value': '12ab34cd56ef78ab90cd12ef34ab56cd',
            'operator': 'testString',
        }
        # Construct a dict representation of a ResourceTagAttribute model
        resource_tag_attribute_model = {
            'name': 'testString',
            'value': 'testString',
            'operator': 'testString',
        }
        # Construct a dict representation of a Resource model
        resource_model = {
            'attributes': [resource_attribute_model],
            'tags': [resource_tag_attribute_model],
        }
        # Construct a dict representation of a NewRuleOperationsApiTypesItem model
        new_rule_operations_api_types_item_model = {
            'api_type_id': 'testString',
            'display_name': 'testString',
            'description': 'testString',
        }
        # Construct a dict representation of a NewRuleOperations model
        new_rule_operations_model = {
            'api_types': [new_rule_operations_api_types_item_model],
        }

        response = self.context_based_restrictions_service.create_rule(
            contexts=[rule_context_model],
            resources=[resource_model],
            description='this is an example of rule',
            operations=new_rule_operations_model,
            enforcement_mode='enabled',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 201
        rule = response.get_result()
        assert rule is not None

    @needscredentials
    def test_list_rules(self):
        response = self.context_based_restrictions_service.list_rules(
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            region='testString',
            resource='testString',
            resource_type='testString',
            service_instance='testString',
            service_name='testString',
            service_type='testString',
            service_group_id='testString',
            zone_id='testString',
            sort='testString',
            enforcement_mode='enabled',
        )

        assert response.get_status_code() == 200
        rule_list = response.get_result()
        assert rule_list is not None

    @needscredentials
    def test_get_rule(self):
        response = self.context_based_restrictions_service.get_rule(
            rule_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        rule = response.get_result()
        assert rule is not None

    @needscredentials
    def test_replace_rule(self):
        # Construct a dict representation of a RuleContextAttribute model
        rule_context_attribute_model = {
            'name': 'networkZoneId',
            'value': '76921bd873115033bd2a0909fe081b45',
        }
        # Construct a dict representation of a RuleContext model
        rule_context_model = {
            'attributes': [rule_context_attribute_model],
        }
        # Construct a dict representation of a ResourceAttribute model
        resource_attribute_model = {
            'name': 'accountId',
            'value': '12ab34cd56ef78ab90cd12ef34ab56cd',
            'operator': 'testString',
        }
        # Construct a dict representation of a ResourceTagAttribute model
        resource_tag_attribute_model = {
            'name': 'testString',
            'value': 'testString',
            'operator': 'testString',
        }
        # Construct a dict representation of a Resource model
        resource_model = {
            'attributes': [resource_attribute_model],
            'tags': [resource_tag_attribute_model],
        }
        # Construct a dict representation of a NewRuleOperationsApiTypesItem model
        new_rule_operations_api_types_item_model = {
            'api_type_id': 'testString',
            'display_name': 'testString',
            'description': 'testString',
        }
        # Construct a dict representation of a NewRuleOperations model
        new_rule_operations_model = {
            'api_types': [new_rule_operations_api_types_item_model],
        }

        response = self.context_based_restrictions_service.replace_rule(
            rule_id='testString',
            if_match='testString',
            contexts=[rule_context_model],
            resources=[resource_model],
            description='this is an example of rule',
            operations=new_rule_operations_model,
            enforcement_mode='disabled',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        rule = response.get_result()
        assert rule is not None

    @needscredentials
    def test_get_account_settings(self):
        response = self.context_based_restrictions_service.get_account_settings(
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        account_settings = response.get_result()
        assert account_settings is not None

    @needscredentials
    def test_create_zone_assignment(self):
        # Construct a dict representation of a EnterpriseTarget model
        enterprise_target_model = {
            'type': 'Account',
            'id': '9ab34cd56ef78ab90cd12ef34ab56cde',
        }
        # Construct a dict representation of a ZoneAssignmentZoneSpec model
        zone_assignment_zone_spec_model = {
            'id': '65810ac762004f22ac19f8f8edf70a34',
        }

        response = self.context_based_restrictions_service.create_zone_assignment(
            account_id='12ab34cd56ef78ab90cd12ef34ab56cd',
            target=enterprise_target_model,
            zones=[zone_assignment_zone_spec_model],
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 201
        zone_assignment_bulk_output = response.get_result()
        assert zone_assignment_bulk_output is not None

    @needscredentials
    def test_list_zone_assignments(self):
        response = self.context_based_restrictions_service.list_zone_assignments(
            account_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            zone_id='testString',
            target_type='Account',
            target_id='testString',
            status='accepted',
            sort='testString',
        )

        assert response.get_status_code() == 200
        zone_assignment_list = response.get_result()
        assert zone_assignment_list is not None

    @needscredentials
    def test_get_zone_assignment(self):
        response = self.context_based_restrictions_service.get_zone_assignment(
            zone_assignment_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 200
        zone_assignment = response.get_result()
        assert zone_assignment is not None

    @needscredentials
    def test_patch_zone_assignment(self):
        response = self.context_based_restrictions_service.patch_zone_assignment(
            zone_assignment_id='testString',
            if_match='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            force=False,
        )

        assert response.get_status_code() == 200
        zone_assignment = response.get_result()
        assert zone_assignment is not None

    @needscredentials
    def test_list_available_service_operations(self):
        response = self.context_based_restrictions_service.list_available_service_operations(
            x_correlation_id='testString',
            transaction_id='testString',
            service_name='testString',
            service_group_id='testString',
            resource_type='testString',
        )

        assert response.get_status_code() == 200
        operations_list = response.get_result()
        assert operations_list is not None

    @needscredentials
    def test_delete_zone(self):
        response = self.context_based_restrictions_service.delete_zone(
            zone_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 204

    @needscredentials
    def test_delete_rule(self):
        response = self.context_based_restrictions_service.delete_rule(
            rule_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
        )

        assert response.get_status_code() == 204

    @needscredentials
    def test_delete_zone_assignment(self):
        response = self.context_based_restrictions_service.delete_zone_assignment(
            zone_assignment_id='testString',
            x_correlation_id='testString',
            transaction_id='testString',
            force=False,
        )

        assert response.get_status_code() == 200
