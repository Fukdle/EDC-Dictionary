# EROAD Analyst Bundle — Data Dictionary

Generated from `EROAD Analyst Data Dictionary.txt` by `scripts/parse_dictionary.py`. Do not edit by hand — re-run the script to regenerate.

## Contents

- [Glossary](#glossary)
- [GENERAL](#general)
- [DIM_DRIVER / Drivers](#dim-driver)
- [DIM_GROUP / Groups](#dim-group)
- [DIM_GROUP_HAS_DRIVERS / GroupHasDrivers](#dim-group-has-drivers)
- [DIM_GROUP_HAS_MACHINES / GroupHasMachines](#dim-group-has-machines)
- [DIM_MACHINE_ACTIVATIONS](#dim-machine-activations)
- [DIM_MACHINE / Machines](#dim-machine)
- [DIM_ORGANISATION](#dim-organisation)
- [DIM_GEOFENCE / Geofences](#dim-geofence)
- [FACT_GEOFENCE_VISIT / GeofenceVisits](#fact-geofence-visit)
- [FACT_DAILY_MACHINE_REPORT / DailyMachineReports](#fact-daily-machine-report)
- [FACT_MACHINE_EVENT](#fact-machine-event)
- [FACT_MACHINE_MOVEMENT](#fact-machine-movement)
- [FACT_LOGBOOK_VIOLATION / LogbookViolations](#fact-logbook-violation)
- [FACT_ELD_VIOLATION / EldViolations](#fact-eld-violation)
- [FACT_OVERSPEED_SESSION / OverspeedSessions](#fact-overspeed-session)
- [FACT_HARSH_DRIVING_EVENT / HarshDrivingEvents](#fact-harsh-driving-event)
- [FACT_FUEL_TRANSACTION / FuelTransactions](#fact-fuel-transaction)
- [FACT_MACHINE_SERVICE / MachineServices](#fact-machine-service)
- [FACT_DRIVER_INSPECTION / DriverInspections](#fact-driver-inspection)
- [FACT_DEFECT_LOG / DefectLogs](#fact-defect-log)
- [FACT_DRIVER_LOG / DriverLogs](#fact-driver-log)
- [FACT_ELD_DRIVER_LOG / EldDriverLogs](#fact-eld-driver-log)
- [FACT_VEHICLE_TRIP / VehicleTrips](#fact-vehicle-trip)
- [FACT_DIGITAL_INPUT_EVENT / DigitalInputEvents](#fact-digital-input-event)

## Glossary

| Term | Definition |
|---|---|
| **Machine** | A vehicle, trailer or asset. |
| **Driver** | An operator of a machine. |
| **Organization** | An account within EROAD. |
| **Group/Fleet** | A collection of machines and/or drivers. Every machine and every driver must be in at least one group. |
| **Depot** | EROAD Web-based UI |
| **Terminal** | A geofence that has an attribute of terminal as set in Depot. |
| **Customer Depot** | A geofence that has an attribute of depot as set in Depot (EROAD Web-based UI). |
| **Geofence** | A location polygon created within Depot to define a geographic site. |
| **RUC** | Refers to Road Usage Charging (NZ only). |
| **Off-road** | Refers to driving on roads or paths not classified as part of the public road network. |
| **Running** | A machine is classified as running on full ignition or the engine is detected to be running. |
| **Stop** | A machine is stopped when the ignition is detected to be off. |
| **Idling** | A vehicle is considered idling if the machine is running greater than 5 minutes with no movement or speed less than 5km/h |
| **RULESET** | A set of pre-defined HOS rules defined for the organization (NA only). Refer to Hours of Service Drivers Final Rule \| FMCSA (dot.gov) for additional information |

## Field Descriptions

<a id="general"></a>
### GENERAL

Fields common to multiple tables.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `GROUP_ID` | `groupId` | UUID | VARCHAR | String | no | Foreign key referring to ID of fleet (or "group") entity. Fleets are collections of machines and/or drivers. |
| 5 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | no | Foreign key referring to ID of driver entity. |
| 6 | `MACHINE_ACTIVATION_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to record of organization-machine mapping. Machines can move between organizations over time, or can be deactivated and reactivated later. |

<a id="dim-driver"></a>
### DIM_DRIVER / Drivers

All drivers and relevant information.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `ALIAS_NAME` | `aliasName` | TEXT | VARCHAR | String | no | 'Alias' field as set in the drivers page in Depot |
| 4 | `FIRST_NAME` | `firstName` | TEXT | VARCHAR | String | no | Driver's first name as set in the drivers page in Depot |
| 5 | `LAST_NAME` | `lastName` | TEXT | VARCHAR | String | no | Driver's last name as set in the drivers page in Depot |
| 6 | `DRIVER_EXTERNAL_ID` | `-` | TEXT | VARCHAR | - | yes | 'External ID' field as set in the drivers page in Depot. Typically used as a common identifier with an external system. |
| 7 | `DRIVER_LICENSE_ID` | `-` | TEXT | VARCHAR | — | yes | License Card ID (Driver ID Card number) of the driver as set in the drivers page in Depot. |
| 8 | `EMAIL` | `-` | TEXT | VARCHAR | - | yes | Driver's email address as set in the drivers page in Depot |
| 9 | `MOBILE_NUMBER` | `-` | TEXT | VARCHAR | - | yes | Driver's mobile number as set in the drivers page in Depot |
| 10 | `LICENSE_JURISDICTION` | `-` | TEXT | VARCHAR | - | yes | Jurisdiction where the driver's license was issued |
| 11 | `TERMINAL_ID` | `-` | UUID | VARCHAR | - | yes | Default home Terminal (see glossary) of the driver. |
| 12 | `ACTIVE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag indicating if the driver is currently active |

<a id="dim-group"></a>
### DIM_GROUP / Groups

All groups in your organisation(s).

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `NAME` | `name` | TEXT | VARCHAR | String | yes | Name of Group as set in Groups (Fleets) configuration page in Depot VALIDFROM_DATETIME DATETIME DATETIME yes Point in time when the group was created, null if created before February 2021 VALIDTO_DATETIME DATETIME DATETIME yes Point in time when the group was removed, null if still active |

<a id="dim-group-has-drivers"></a>
### DIM_GROUP_HAS_DRIVERS / GroupHasDrivers

Maps which drivers are assigned to each group.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | no | Foreign key referring to ID of driver entity. |
| 4 | `GROUP_ID` | `groupId` | UUID | VARCHAR | String | no | Foreign key referring to ID of fleet (or "group") entity. Fleets are collections of machines and/or drivers. VALIDFROM_DATETIME DATETIME DATETIME yes Point in time when the group-driver mapping was created, null if created before February 2021 VALIDTO_DATETIME DATETIME DATETIME yes Point in time when the group-driver mapping was removed, null if still active |

<a id="dim-group-has-machines"></a>
### DIM_GROUP_HAS_MACHINES / GroupHasMachines

Maps which machines are assigned to each group.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `GROUP_ID` | `groupId` | UUID | VARCHAR | String | no | Foreign key referring to ID of fleet (or "group") entity. Fleets are collections of machines and/or drivers. VALIDFROM_DATETIME DATETIME DATETIME yes Point in time when the group-machine mapping was created, null if created before February 2021 VALIDTO_DATETIME DATETIME DATETIME yes Point in time when the group-machine mapping was removed, null if still active |

<a id="dim-machine-activations"></a>
### DIM_MACHINE_ACTIVATIONS

All machines and the time periods that they had an active EROAD connection to your organisation(s).

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `-` | UUID | VARCHAR | - | — | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | — | Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `-` | UUID | VARCHAR | - | — | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `MAKE` | `-` | TEXT | VARCHAR | - | — | Brand of the machine (e.g. Toyota) |
| 5 | `MODEL` | `-` | TEXT | VARCHAR | - | — | Name of the product in relation to the machine brand (e.g. Hilux) |
| 6 | `MACHINE_TYPE` | `-` | TEXT | VARCHAR | - | — | Classification of machine type [Vehicle / Trailer / Asset] |
| 7 | `YEAR_OF_MANUFACTURE` | `-` | DATE (YEAR) | NUMBER | - | — | The year the machine was manufactured (e.g. 1991) |
| 8 | `VEHICLE_WEIGHT_TYPE` | `-` | TEXT | VARCHAR | - | — | Weight classification of the machine [Heavy / Light] |
| 9 | `IS_RUC_VEHICLE` | `-` | BOOLEAN | BOOLEAN | - | — | Flag to identify if an machine is subject to and is monitored for Road Usage Charges |
| 10 | `AXLE_COUNT` | `-` | NUMERIC | NUMBER | - | — | Number of axles on the machine (e.g. 2) |
| 11 | `FUEL_TYPE` | `-` | TEXT | VARCHAR | - | — | Fuel product type consumed by the machine (e.g. Diesel) |
| 12 | `REGISTRATION_PLATE` | `-` | TEXT | VARCHAR | - | — | License / registration plate identifier allocated by transport authority (e.g. ABC123). May be null as not registered. |
| 13 | `DISPLAY_NAME` | `-` | TEXT | VARCHAR | - | — | Alternative identifier of the machine (e.g. John's Hilux) |
| 14 | `ACTIVATION_START_DATETIME` | `-` | DATETIME | TIMESTAMP_NTZ | - | — | (UTC) Start date and time where the machine was associated / activated within the organization |
| 15 | `ACTIVATION_END_DATETIME` | `-` | DATETIME | TIMESTAMP_NTZ | - | — | (UTC) End date and time where the machine was dis-associated / deactivated within the organization |
| 16 | `ASSET_CODE` | `-` | TEXT | VARCHAR | — | — | 'Asset Code' field as set against the machine in the vehicle page in Depot. Typically used as a common identifier with an external system. |
| 17 | `SHARED_MACHINE` | `-` | BOOLEAN | BOOLEAN | — | — | Flag to identify if the machine is shared into the organization via EROAD Share rather than belonging to the organization SHARING_ORGANISATION - If shared, this is the name of the organization which has shared the machine |

<a id="dim-machine"></a>
### DIM_MACHINE / Machines

All machines in your organisation(s).

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `—` | UUID | VARCHAR | String | no | Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. |
| 3 | `MAKE` | `make` | TEXT | VARCHAR | String | yes | Brand of the machine (e.g. Toyota) |
| 4 | `MODEL` | `model` | TEXT | VARCHAR | String | yes | Name of the product in relation to the machine brand (e.g. Hilux) |
| 5 | `VIN` | `—` | TEXT | VARCHAR | — | yes | VIN number of vehicle |
| 6 | `YEAR_OF_MANUFACTURE` | `manufactureYear` | DATE (YEAR) | NUMBER | Integer | yes | The year the machine was manufactured (e.g. 1991) |
| 7 | `IS_RUC_VEHICLE` | `isRucVehicle` | BOOLEAN | BOOLEAN | Boolean | yes | Flag to identify if an machine is subject to and is monitored for Road Usage Charges |
| 8 | `AXLE_COUNT` | `axleCount` | NUMERIC | NUMBER | Integer | yes | Number of axles on the machine (e.g. 2) |
| 9 | `-` | `fuelType` | TEXT | VARCHAR | String | yes | Fuel product type consumed by the machine (e.g. Diesel) |
| 10 | `MACHINE_TYPE` | `machineType` | TEXT | VARCHAR | String | yes | Classification of asset type [VEHICLE/TRAILER/ASSET] |
| 11 | `ACTIVE_REGISTRATION_PLATE` | `registrationPlate` | TEXT | VARCHAR | String | yes | License / registration plate identifier allocated by transport authority (e.g. ABC123). May be null as not registered. |
| 12 | `ACTIVE_DISPLAY_NAME` | `displayName` | TEXT | VARCHAR | String | yes | Alternative identifier of the machine (e.g. John's Hilux) |
| 13 | `VEHICLE_WEIGHT_TYPE` | `vehicleWeightType` | TEXT | VARCHAR | String | yes | Weight classification of the machine [HEAVY/LIGHT] |
| 14 | `-` | `purchaseDate` | DATE | TIMESTAMP_NTZ | Date | yes | Date the machine was purchased in organization's local time zone |
| 15 | `-` | `purchasePrice` | CURRENCY | FLOAT | BigDecimal | yes | Price that machine was purchased at (e.g. 50000.000) |
| 16 | `ACTIVE_ASSET_CODE` | `assetCode` | TEXT | VARCHAR | String | yes | 'Asset Code' field as set against the machine in the vehicle page in Depot. Typically used as a common identifier with an external system. |
| 17 | `ACTIVE_COST_CENTER` | `costCenter` | TEXT | VARCHAR | String | yes | 'Cost Center' field as set against the machine in the vehicle page in Depot. Typically used as a common identifier with an external system. |
| 18 | `IS_SHARED` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="dim-organisation"></a>
### DIM_ORGANISATION

Organisation(s) and relevant information.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `-` | UUID | VARCHAR | - | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `COMMON_IDENTIFIER` | `-` | TEXT | VARCHAR | - | no | "Common Identifier" field as set against the Organization in the Organization page in Depot. Typically used as a common identifier with an external system. |
| 3 | `NAME` | `-` | TEXT | VARCHAR | - | no | Name of the Organization as set in Organization page in Depot (e.g. XYZ Holdings Limited) |
| 4 | `RUC_CUSTOMER_NUMBER` | `-` | TEXT | VARCHAR | - | yes | Customer number for the Road Usage Charging platform |
| 5 | `LOCALE` | `-` | TEXT | VARCHAR | - | yes | Language setting for the Organization |
| 6 | `TIMEZONE` | `-` | TEXT | VARCHAR | - | yes | Time zone of the organization |

<a id="dim-geofence"></a>
### DIM_GEOFENCE / Geofences

All geofences and their geographic area.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `COMMON_IDENTIFIER` | `-` | NUMERIC | NUMBER | - | no | Used as a common identifier with an external system. |
| 3 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 4 | `NAME` | `name` | TEXT | VARCHAR | String | no | Name of Geofence as set in Geofence page in Depot (e.g. Construction Site A) |
| 5 | `TYPES` | `-` | LIST | ARRAY | - | yes | List of types of Geofence as set in Geofence page in Depot (e.g. No Go Zone) |
| 6 | `GEOMETRY` | `geometry` | LIST (COORDINATE) | VARCHAR | String | yes | Linestring of the Geofence polygon (e.g. POLYGON((145.283546922665 -26.976599411583,186.98344234235......))) |
| 7 | `ACTIVE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag indicating if the geofence is still active |

<a id="fact-geofence-visit"></a>
### FACT_GEOFENCE_VISIT / GeofenceVisits

Details of your machines entering and exiting geofences.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `GEOFENCE_ID` | `geofenceId` | UUID | VARCHAR | String | no | Foreign key referring to ID of Geofence entity. |
| 5 | `ENTRY_DATETIME` | `entryDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | (UTC) Date and time the machine entered the geofence to which the record pertains. |
| 6 | `EXIT_DATETIME` | `exitDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | (UTC) Date and time the machine exited the geofence to which the record pertains. |
| 7 | `ENTRY_ODOMETER` | `entryOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer of machine at entry into geofence to which the record pertains. (e.g. 134992.000) |
| 8 | `EXIT_ODOMETER` | `exitOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer of machine at exit from geofence to which the record pertains. (e.g. 134997.000) |
| 9 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-daily-machine-report"></a>
### FACT_DAILY_MACHINE_REPORT / DailyMachineReports

Summary of daily activity for each machine. This includes distance, idle and running time.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `MACHINE_ACTIVATION_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to record of organization-machine mapping. Machines can move between organizations over time, or can be deactivated and reactivated later. |
| 5 | `START_LOCAL_DATE` | `startLocalDate` | DATE | DATE | Date | no | Day to which records pertain in organization's local time zone |
| 6 | `TIMEZONE` | `timezone` | TEXT | VARCHAR | String | no | Organization's time zone |
| 7 | `DISTANCE` | `distance` | NUMERIC | FLOAT | BigDecimal | no | Total distance accumulated for the day and the machine to which the record pertains |
| 8 | `OFFROAD_DISTANCE` | `offroadDistance` | NUMERIC | FLOAT | BigDecimal | yes | Total distance travelled off-road for the day and the machine to which the record pertains. Estimated, unverified, not suitable for tax purposes. |
| 9 | `DEGRADED_DISTANCE` | `degradedDistance` | NUMERIC | FLOAT | BigDecimal | yes | Total distance considered degraded for the day and the machine to which the record pertains. Occurs when EROAD device loses GPS signal or is unpowered. |
| 10 | `RUNNING_TIME_SECONDS` | `runningTimeSeconds` | TIME (SECONDS) | NUMBER | Integer | no | Total seconds the engine was running for the day and the machine to which the record pertains. If EROAD device is not connected to true idle, this is based on ignition position. |
| 11 | `STOP_TIME_SECONDS` | `stopTimeSeconds` | TIME (SECONDS) | NUMBER | Integer | no | Total seconds the engine was not running for the day and the machine to which the record pertains. If EROAD device is not connected to true idle, this is based on ignition position. |
| 12 | `IDLE_TIME_SECONDS` | `idleTimeSeconds` | TIME (SECONDS) | NUMBER | Integer | no | Total seconds where the engine is considered running on occasions which the machine has not moved for > 5min, for the day and the machine to which the record pertains. |
| 13 | `IDLE_OFFROAD_TIME_SECONDS` | `idleOffroadTimeSeconds` | TIME (SECONDS) | NUMBER | Integer | no | Total seconds where the engine is considered running on occasions which the machine has not moved for > 5min and was in a location considered off a public road, for the day and the machine to which the record pertains. |
| 14 | `LOW_IDLE_EVENT_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of low severity idle events for the day and the machine to which the record pertains |
| 15 | `MEDIUM_IDLE_EVENT_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of medium severity idle events for the day and the machine to which the record pertains |
| 16 | `HIGH_IDLE_EVENT_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of high severity idle events for the day and the machine to which the record pertains |
| 17 | `SITE_VISIT_COUNT` | `-` | NUMERIC | NUMBER | - | no | Total geofences visited for the day and the machine to which the record pertains |
| 18 | `LOW_OVERSPEED_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of low severity overspeed events for the day and the machine to which the record pertains |
| 19 | `MEDIUM_OVERSPEED_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of medium severity overspeed events for the day and the machine to which the record pertains |
| 20 | `HIGH_OVERSPEED_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of high severity overspeed events for the day and the machine to which the record pertains |
| 21 | `VIRTUAL_SPEED_COUNT` | `-` | NUMERIC | NUMBER | - | no | Count of overspeed events that occurred in a geofence for the day and the machine to which the record pertains |
| 22 | `SENSOR1_TOTAL_TIME` | `-` | TIME (SECONDS) | NUMBER | - | yes | Input sensor 1 total activation seconds for the day and the machine to which the record pertains |
| 23 | `SENSOR1_TOTAL_DISTANCE` | `-` | NUMERIC | NUMBER | - | yes | Total distance accumulated while input sensor 1 was active for the day and the machine to which the record pertains |
| 24 | `SENSOR2_TOTAL_TIME` | `-` | TIME (SECONDS) | NUMBER | - | yes | Input sensor 2 total activation seconds for the day and the machine to which the record pertains |
| 25 | `SENSOR2_TOTAL_DISTANCE` | `-` | NUMERIC | NUMBER | - | yes | Total distance accumulated while input sensor 2 was active for the day and the machine to which the record pertains |
| 26 | `SENSOR3_TOTAL_TIME` | `-` | TIME (SECONDS) | NUMBER | - | yes | Input sensor 3 total activation seconds for the day and the machine to which the record pertains |
| 27 | `SENSOR3_TOTAL_DISTANCE` | `-` | NUMERIC | NUMBER | - | yes | Total distance accumulated while input sensor 3 was active for the day and the machine to which the record pertains |
| 28 | `DEPOT_TOTAL_TIME` | `-` | TIME (SECONDS) | NUMBER | - | yes | Total seconds accumulated at the depot for the day and the machine to which the record pertains |
| 29 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 30 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="fact-machine-event"></a>
### FACT_MACHINE_EVENT

A detailed history of important machine activity including ignition on/off, idle, trailer connect/disconnect and I/O on/off.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `-` | UUID | VARCHAR | - | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `EVENT_DATETIME` | `-` | DATETIME | TIMESTAMP_NTZ | - | — | (UTC) Date and time to which record pertains (includes time zone NTZ). |
| 5 | `ODOMETER` | `-` | NUMERIC | NUMBER | - | — | Odometer of the machine at time of the event to which the record pertains. (e.g. 134992.000) |
| 6 | `LATITUDE` | `-` | COORDINATE | FLOAT | - | — | GPS latitude at time of the event to which the record pertains. (E.g. 145.283546) |
| 7 | `LONGITUDE` | `-` | COORDINATE | FLOAT | - | — | GPS longitude at time of the event to which the record pertains. (E.g. -26.976599411) |
| 8 | `LOCATION` | `-` | TEXT | VARCHAR | - | — | Address or geofence at time of the event to which the record pertains. (e.g. 51 Baker Street, Westbrook, Haywood, NC) |
| 9 | `SPEED` | `-` | NUMERIC | NUMBER | - | — | Current speed at time of the event to which the record pertains. |
| 10 | `EVENT_TYPE` | `-` | TEXT | VARCHAR | - | — | Type of event generated to which the record pertains. (E.g. TrailerConnect, VehicleStopped,...) |
| 11 | `ADDITIONAL_DATA` | `-` | JSON | VARIANT | - | — | JSON string of any additional data associated with the event to which the record pertains. (e.g. { "AdditionalData": "Trailer Unhitched" }) |
| 12 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 13 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="fact-machine-movement"></a>
### FACT_MACHINE_MOVEMENT

A detailed history of machine location.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `-` | UUID | VARCHAR | - | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `EVENT_DATETIME` | `-` | DATETIME | TIMESTAMP_NTZ | - | — | (UTC) Date and time to which record pertains (includes time zone NTZ). |
| 5 | `ODOMETER` | `-` | NUMERIC | NUMBER | - | — | Odometer at time of the event for the date, time and the machine to which the record pertains. (e.g. 134992.000) |
| 6 | `LATITUDE` | `-` | COORDINATE | FLOAT | - | — | GPS latitude at time of the event for the date, time and the machine to which the record pertains (E.g. 145.283546) |
| 7 | `LONGITUDE` | `-` | COORDINATE | FLOAT | - | — | GPS longitude at time of the event for the date, time and the machine to which the record pertains (E.g. -26.976599411) |
| 8 | `LOCATION` | `-` | TEXT | VARCHAR | - | — | Address or geofence at time of the event for the date, time and the machine to which the record pertains (e.g. Southland Depot) |
| 9 | `SPEED` | `-` | NUMERIC | NUMBER | - | — | Current speed at time of the event for the date, time and the machine to which the record pertains |
| 10 | `IS_TURNING` | `-` | BOOLEAN | BOOLEAN | - | — | True / False flag to indicate if the vehicle was turning at time of the event for the date, time and the machine to which the record pertains |
| 11 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-logbook-violation"></a>
### FACT_LOGBOOK_VIOLATION / LogbookViolations

Instances where drivers have breached work time rules under NZTA commercial safety regulation.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 4 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 5 | `START_LOCAL_DATETIME` | `startLocalDateTime` | DATE | DATE | Timestamp | yes | Day to which the record pertains in organization's local time zone |
| 6 | `KIND` | `kind` | NUMERIC | NUMBER | Integer | yes | Index indicating the rule type |
| 7 | `VEHICLE_REGISTRATION` | `vehicleRegistration` | TEXT | VARCHAR | String | yes | License / registration plate identifier allocated by transport authority (E.g. YZ4292) |
| 8 | `RULE` | `rule` | TEXT | VARCHAR | String | yes | remove this field |
| 9 | `RULE_NAME` | `ruleName` | TEXT | VARCHAR | String | yes | Name of the rule that was violated (E.g. 13h Max Work) |
| 10 | `DURATION_SECONDS` | `durationSeconds` | TIME (SECONDS) | NUMBER | Integer | yes | Duration of the violation in seconds for the day and the driver to which the record pertains (e.g. 16200) |
| 11 | `DURATION` | `duration` | TEXT | VARCHAR | String | yes | Total duration of the violation in time format for the Rule Name, day and the driver to which the record pertains (e.g. 04:30:00) |
| 12 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-eld-violation"></a>
### FACT_ELD_VIOLATION / EldViolations

Instances where drivers have breached Hours of Service under FMCSA regulation.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | no | Foreign key referring to ID of driver entity. |
| 4 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 5 | `LOCAL_DATE` | `localDate` | DATE | DATE | Date | yes | Day to which the record pertains in organization's local time zone |
| 6 | `DURATION_MINUTES` | `durationMinutes` | TIME (MINUTES) | NUMBER | Integer | yes | Duration of the violation in minutes to which the record pertains. (E.g. 12) |
| 7 | `RULESET_TYPE_ID` | `rulesetTypeId` | TEXT | VARCHAR | String | yes | HOS Rule Type associated with this violation (E.g. US_70_8_V2) |
| 8 | `VIOLATION_COUNT` | `violationCount` | NUMERIC | NUMBER | Integer | yes | Count of violations that occurred for specific Violation Type within the record date (typically one event per 24hr period) |
| 9 | `VIOLATION_TYPE` | `violationType` | TEXT | VARCHAR | String | yes | Type of violation that occurred to which the record pertains. (E.g. ShiftLimitViolation) |
| 10 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-overspeed-session"></a>
### FACT_OVERSPEED_SESSION / OverspeedSessions

Detailed instances where machines have exceeded a defined speed limit.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `MACHINE_ACTIVATION_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to record of organization-machine mapping. Machines can move between organizations over time, or can be deactivated and reactivated later. |
| 5 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 6 | `START_DATETIME` | `startDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the start of the over speed session to which record pertains. |
| 7 | `END_DATETIME` | `endDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the end of the over speed session to which record pertains. |
| 8 | `START_LATITUDE` | `startLatitude` | COORDINATE | FLOAT | BigDecimal | yes | Latitude at the start of the over speed session for the date, time, driver and the machine to which the record pertains (E.g. 145.283546) |
| 9 | `END_LATITUDE` | `endLatitude` | COORDINATE | FLOAT | BigDecimal | yes | Latitude at the end of the over speed session for the date, time, driver and the machine to which the record pertains (E.g. 145.283546) |
| 10 | `START_LONGITUDE` | `startLongitude` | COORDINATE | FLOAT | BigDecimal | yes | Longitude at the start of the over speed session for the date, time, driver and the machine to which the record pertains (E.g. -75.34535) |
| 11 | `END_LONGITUDE` | `endLongitude` | COORDINATE | FLOAT | BigDecimal | yes | Longitude at the end of the over speed session for the date, time, driver and the machine to which the record pertains (E.g. -75.34535) |
| 12 | `START_ODOMETER` | `startOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the start of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 134992.000) |
| 13 | `END_ODOMETER` | `endOdomoter` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the end of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 135992.000) |
| 14 | `START_SPEED` | `startSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the start of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 56.00000) |
| 15 | `END_SPEED` | `endSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the end of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 53.00000) |
| 16 | `START_SPEED_LIMIT` | `startSpeedLimit` | NUMERIC | NUMBER | BigDecimal | yes | Speed Limit at the start of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 50.00000) |
| 17 | `END_SPEED_LIMIT` | `endSpeedLimit` | NUMERIC | NUMBER | BigDecimal | yes | Speed Limit at the end of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 50.00000) |
| 18 | `START_LOCATION` | `startLocation` | TEXT | VARCHAR | String | yes | Reverse geocoded address / Location at the start of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. Tarawera Rd, Lake Okareka, Bay Of Plenty) |
| 19 | `END_LOCATION` | `endLocation` | TEXT | VARCHAR | String | yes | Reverse geocoded address / Location at the end of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 1234 Twin Coast Hwy, Kaiwaka, Northland) |
| 20 | `MAX_SPEED` | `maxSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Top speed recorded for the duration of the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 70.00000) |
| 21 | `MAX_SPEED_BAND` | `maxSpeedBand` | NUMERIC | NUMBER | BigDecimal | yes | Most restrictive speed band violated during the over speed session for the date, time, driver and the machine to which the record pertains (e.g. 1.00000) [1 - Low, 2 - Medium, 3 - High, 4 - Virtual Speed Camera) |
| 22 | `MIN_SPEED_LIMIT` | `minSpeedLimit` | NUMERIC | NUMBER | BigDecimal | yes | Most restrictive speed limit violated during the over speed session for the date, time, driver and the machine to which the record pertains. If there were multiple speed limits violated during the over speed session, the lowest speed limit will be displayed. (e.g. 60.00000) |
| 23 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 24 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="fact-harsh-driving-event"></a>
### FACT_HARSH_DRIVING_EVENT / HarshDrivingEvents

Detailed instances where machines have performed a harsh acceleration or deceleration.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 5 | `END_DATETIME` | `endDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the harsh driving event to which the record pertains. |
| 6 | `ODOMETER` | `odometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the end of the harsh driving event to which the record pertains. (e.g. 93822.716) |
| 7 | `START_SPEED` | `startSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the beginning of the harsh driving event to which the record pertains. (e.g. 46) |
| 8 | `END_SPEED` | `endSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the end of the harsh driving event to which the record pertains. (e.g. 23) |
| 9 | `MAX_ACCELERATION` | `maxAcceleration` | NUMERIC | FLOAT | BigDecimal | yes | Maximum acceleration / deceleration during the harsh driving event to which the record pertains. (e.g. Acceleration: 4.14, Deceleration: -3.05) APAC - m/s2 \| NA - ft/s2 |
| 10 | `LOCATION` | `location` | TEXT | VARCHAR | String | yes | Reverse geocoded address / Location of the event to which the record pertains. (e.g. Lindis Pass-tarras Rd, Tarras, Otago) |
| 11 | `LATITUDE` | `latitude` | COORDINATE | FLOAT | BigDecimal | yes | GPS latitude of the event to which the record pertains. (e.g. -45.935401) |
| 12 | `LONGITUDE` | `longitude` | COORDINATE | FLOAT | BigDecimal | yes | GPS longitude of the event to which the record pertains. (e.g. 188.027036) |
| 13 | `HARSH_DRIVING_TYPE` | `harshDrivingType` | TEXT | VARCHAR | String | yes | Type of harsh driving event that occurred to which the record pertains. (e.g. HarshAcceleration / HarshBraking) |
| 14 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 15 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="fact-fuel-transaction"></a>
### FACT_FUEL_TRANSACTION / FuelTransactions

Detailed machine fuel (or related) purchase records. These are recorded by an EROAD user or provided by a third-party fuel supplier integration.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 5 | `FUEL_TRANSACTION_ID` | `fuelTransactionId` | NUMERIC | NUMBER | String | yes | Transaction ID as supplied by the fuel card company to which the record pertains. (e.g. 19986276) |
| 6 | `TRANSACTION_DATETIME` | `transactionDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | no | UTC Date & Time of the fuel transaction to which the record pertains. |
| 7 | `SUPPLIER` | `supplier` | TEXT | VARCHAR | String | yes | Name of the supplying fuel company to which the record pertains. (Mobil Northcote) |
| 8 | `CUSTOMER_NAME` | `customerName` | TEXT | VARCHAR | String | yes | Customer name of the organization as recorded by the fuel company to which the record pertains. (e.g. Thornley Holdings) |
| 9 | `CUSTOMER_ACCOUNT_NUMBER` | `customerAccountNumber` | TEXT | VARCHAR | String | yes | Customer number of the organization as recorded by the fuel company to which the record pertains. (e.g. ABC645584) |
| 10 | `SOURCE_COMPONENT` | `sourceComponent` | TEXT | VARCHAR | String | yes | Source of the fuel transaction record (API integration - THIRD_PARTY / via ebox - EVENT / import - UI) to which the record pertains. |
| 11 | `PRODUCT_CODE` | `productCode` | TEXT | VARCHAR | String | yes | Product name associated with the transaction to which the record pertains. (e.g. DIESEL, LPG, OIL, PETROL,...) |
| 12 | `QUANTITY` | `quantity` | NUMERIC | NUMBER | BigDecimal | no | Quantity of product purchased for the transaction to which the record pertains. (e.g. 49.200000000000000000) |
| 13 | `COST` | `cost` | CURRENCY | NUMBER | BigDecimal | yes | Cost of the transaction to which the record pertains. (e.g. 54.070000000000000000) |
| 14 | `CONSUMER` | `consumer` | TEXT | VARCHAR | String | yes | Asset that consumed the product (Vehicle / asset) to which the record pertains. (e.g. VEHICLE) |
| 15 | `TAX_PAID` | `taxPaid` | BOOLEAN | BOOLEAN | Boolean | yes | Flag to indicate if tax was paid for the transaction to which the record pertains. |
| 16 | `SOURCE` | `source` | TEXT | VARCHAR | String | yes | Identifies if the transaction was Retail or Bulk to which the record pertains. Retail refers to commercial filling stations and bulk commonly refers to fuel filled at the customer depot. |
| 17 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-machine-service"></a>
### FACT_MACHINE_SERVICE / MachineServices

Records of machine services and when they occurred. <Check if only historical>

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `SERVICE_TYPE` | `serviceType` | TEXT | VARCHAR | String | yes | Type of service performed on the asset to which the record pertains. (e.g. COF, Tyres, ...) |
| 5 | `SERVICE_SUPPLIER` | `serviceSupplier` | TEXT | VARCHAR | String | yes | Workshop or supplier that performed the service to which the record pertains. (e.g. General Tyres Ltd) |
| 6 | `ODOMETER` | `odometer` | NUMERIC | NUMBER | BigDecimal | yes | Odometer of the asset at time of the service to which the record pertains. (e.g. 1430052) |
| 7 | `INVOICE_NUMBER` | `invoiceNumber` | NUMERIC | VARCHAR | String | yes | Invoice number supplied by the servicing company to which the record pertains. (e.g. PI00243926) |
| 8 | `AMOUNT` | `amount` | CURRENCY | NUMBER | BigDecimal | yes | Total cost of the service to which the record pertains. (e.g. 619.83) |
| 9 | `SERVICE_LOCAL_DATE` | `serviceLocalDate` | DATE | DATE | Date | yes | Day to which the record pertains in organization's local time zone |
| 10 | `CUSTOM_NAME` | `customName` | TEXT | VARCHAR | String | yes | Name of any custom service as created in Depot to which the record pertains. (e.g. 2 NEW TYRES) |
| 11 | `SERVICE_HOURS` | `serviceHours` | TIME (HOURS) | NUMBER | Integer | yes | Engine hours of the machine at the time of the service to which the record pertains. (e.g. 22121) |
| 12 | `SERVICE_EBOX_READING` | `serviceEboxReading` | NUMERIC | NUMBER | Integer | yes | EBOX Odometer reading at the time of the service to which the record pertains. (e.g. 1430052) |
| 13 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-driver-inspection"></a>
### FACT_DRIVER_INSPECTION / DriverInspections

Details of machine inspections performed by a driver.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `MACHINE_ACTIVATION_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to record of organization-machine mapping. Machines can move between organizations over time, or can be deactivated and reactivated later. |
| 5 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | no | Foreign key referring to ID of driver entity. |
| 6 | `INSPECTION_TYPE` | `inspectionType` | TEXT | VARCHAR | String | no | Type of inspection performed (Pre Trip / Post Trip) to which the record pertains. |
| 7 | `INSPECTION_DATETIME` | `inspectionDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | no | UTC Date & Time of the service to which the record pertains. |
| 8 | `INSPECTION_RESULT` | `inspectionResult` | TEXT | VARCHAR | String | no | Result of the inspection to which the record pertains. (e.g. ATTENTION, FAIL, PASS ) |
| 9 | `DURATION_SECONDS` | `durationSeconds` | TIME (SECONDS) | NUMBER | Integer | yes | Total duration of the inspection in seconds to which the record pertains. (e.g. 190) |
| 10 | `INSPECTION_VEHICLE_TYPE` | `inspectionVehicleType` | TEXT | VARCHAR | String | no | Type of asset that was inspected to which the record pertains. (e.g. HeavyVehicle, Trailer, ...) |
| 11 | `SAFE_TO_DRIVE` | `safeToDrive` | BOOLEAN | BOOLEAN | Boolean | no | Flag to indicate if the asset is safe to be operated based on inspection result |
| 12 | `SOURCE` | `source` | TEXT | VARCHAR | String | yes | Device used to perform the inspection to which the record pertains. (e.g. Ebox / Mobile App) |
| 13 | `DEFECT_IDS` | `defectIds` | LIST | ARRAY | String | yes | ODATA: List of Defect IDs generated during the inspection (JSON). Foreign key to referring DEFECT_ID of DefectLogs entity EDC: List of Defect IDs generated during the inspection (JSON). Foreign key to referring DEFECT_ID of FACT_DEFECT_LOG entity |
| 14 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-defect-log"></a>
### FACT_DEFECT_LOG / DefectLogs

All machine defects recorded by a driver during inspection and their subsequent status changes.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `DEFECT_ID` | `defectId` | UUID | VARCHAR | String | yes | Identity of a unique defect |
| 5 | `INSPECTION_CATEGORY_NAME` | `inspectionCategoryName` | TEXT | VARCHAR | String | yes | Area of the asset where the defect occurred to which the record pertains. (e.g. Right Side, Front, Exterior, ...) |
| 6 | `ITEM_NAME` | `itemName` | TEXT | VARCHAR | String | yes | Name of the defective item to which the record pertains. (e.g. Headlights, Tyres and Wheels, ...) |
| 7 | `INSPECTION_ITEM_RESULT` | `inspectionItemResult` | TEXT | VARCHAR | String | yes | Result of the inspected item to which the record pertains. (e.g. ATTENTION, FAIL, PASS ) |
| 8 | `SAFE_TO_DRIVE` | `safeToDrive` | BOOLEAN | BOOLEAN | Boolean | yes | Flag to indicate if the asset is safe to be operated to which the record pertains. (e.g. TRUE / FALSE) |
| 9 | `DESCRIPTION` | `description` | TEXT | VARCHAR | String | yes | Comments recorded by driver to which the record pertains. (e.g. hydraulic oil filter for ram came lose lost about a 1\\4 or a liter of oil) |
| 10 | `STATUS` | `status` | TEXT | VARCHAR | String | yes | Status of the recorded defect to which the record pertains. (e.g. SERVICE_SCHEDULED, REPORTED, REPAIRING, ...) |
| 11 | `STATUS_INITIATED_DATETIME` | `statusInitiatedDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time when status of the defect was updated. |
| 12 | `IS_SERVICE_REPAIR` | `isServiceRepair` | BOOLEAN | BOOLEAN | Boolean | yes | Flag to indicate if the defect is a service repair |
| 13 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-driver-log"></a>
### FACT_DRIVER_LOG / DriverLogs

APAC: Driver login and logouts recorded by an EHUBO. This does not include Logbook driver logins. NA: Driver login and logouts recorded by an EHUBO. This does not include ELD driver logins.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 5 | `LOGIN_DATETIME` | `loginDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the driver login event to which the record pertains. |
| 6 | `LOGOUT_DATETIME` | `logoutDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the driver logout event to which the record pertains. |
| 7 | `LOGIN_ODOMETER` | `loginOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at login to which the record pertains. (e.g. 122940.64) |
| 8 | `LOGOUT_ODOMETER` | `logoutOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at logout to which the record pertains. (e.g. 122969.453) |
| 9 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-eld-driver-log"></a>
### FACT_ELD_DRIVER_LOG / EldDriverLogs

Driver login and logouts recorded by an EHUBO. This does not include ELD driver logins.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 5 | `LOGIN_DATETIME` | `loginDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the ELD driver login event to which the record pertains. |
| 6 | `LOGOUT_DATETIME` | `logoutDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time of the ELD driver logout event to which the record pertains. |
| 7 | `LOGIN_ODOMETER` | `loginOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at login to which the record pertains. (e.g. 122940.64) |
| 8 | `LOGOUT_ODOMETER` | `logoutOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at logout to which the record pertains. (e.g. 122969.453) |
| 9 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |

<a id="fact-vehicle-trip"></a>
### FACT_VEHICLE_TRIP / VehicleTrips

Details of machine trips (ignition on to ignition off) recorded by an EHUBO.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `MACHINE_ACTIVATION_ID` | `-` | UUID | VARCHAR | - | no | Foreign key referring to record of organization-machine mapping. Machines can move between organizations over time, or can be deactivated and reactivated later. |
| 5 | `DRIVER_ID` | `driverId` | UUID | VARCHAR | String | yes | Foreign key referring to ID of driver entity. |
| 6 | `START_DATETIME` | `startDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time at the start of the trip - Ignition on to which the record pertains. |
| 7 | `END_DATETIME` | `endDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time at the end of the trip - Ignition off to which the record pertains. |
| 8 | `START_ODOMETER` | `startOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the start of the trip to which the record pertains. (e.g. 122940.64) |
| 9 | `END_ODOMETER` | `endOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the end of the trip to which the record pertains. (e.g. 122969.453) |
| 10 | `START_LOCATION` | `startLocation` | TEXT | VARCHAR | String | yes | Reverse geocoded address / Location at the start of the trip to which the record pertains. (e.g. BP Wairakei, BP Wairakei Truck Stop) |
| 11 | `END_LOCATION` | `endLocation` | TEXT | VARCHAR | String | yes | Reverse geocoded address / Location at the end of the trip to which the record pertains. (e.g. Countdown Favona) |
| 12 | `LINESTRING` | `linestring` | LIST | VARCHAR | String | yes | Linestring coordinates of all positions logged within trip. Ordered by Date & Time to which the record pertains. (e.g. LINESTRING((145.283546922665 -26.976599411583,186.98344234235......))) |
| 13 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 14 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization |

<a id="fact-digital-input-event"></a>
### FACT_DIGITAL_INPUT_EVENT / DigitalInputEvents

Details of digital input activations and associated deactivations recorded by an EHUBO.

| # | Data Connector | OData API | Type | Snowflake | OData Type | Nullable | Description |
|---|---|---|---|---|---|---|---|
| 1 | `ID` | `id` | UUID | VARCHAR | String | no | Globally unique record identifier (available for all facts and dimensions). |
| 2 | `ORGANISATION_ID` | `organisationId` | UUID | VARCHAR | String | no | ODATA: Foreign key referring to ID of organization entity. Used as a path-prefix for the OData API, therefore the OData endpoints can only return data of exactly one organization. EDC: Foreign key referring to ID of organization entity. Data Connector users can potentially access data from more than one organization. |
| 3 | `MACHINE_ID` | `machineId` | UUID | VARCHAR | String | no | Foreign key referring to ID of machine entity. Machines can be of type VEHICLE, TRAILER or ASSET (see also field MACHINE_TYPE). |
| 4 | `SENSOR_NUMBER` | `sensorNumber` | NUMERIC | NUMBER | Integer | yes | Number of the Digital Input that was triggered to which the record pertains. (e.g. 1) |
| 5 | `SENSOR_NAME` | `sensorName` | TEXT | VARCHAR | String | yes | Name of the Digital Input / Sensor to which the record pertains. (e.g. Front Door) |
| 6 | `START_DATETIME` | `startDateTIme` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time at the start of the input activation to which the record pertains. |
| 7 | `END_DATETIME` | `endDateTime` | DATETIME | TIMESTAMP_NTZ | Timestamp | yes | UTC Date & Time at the end of the input activation to which the record pertains. |
| 8 | `START_ODOMETER` | `startOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the start of the input activation to which the record pertains. (e.g. 26208.000) |
| 9 | `END_ODOMETER` | `endOdometer` | NUMERIC | FLOAT | BigDecimal | yes | Odometer at the end of the input activation to which the record pertains. (e.g. 26208.000) |
| 10 | `START_SPEED` | `startSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the start of the input activation to which the record pertains. (e.g. 0.0) |
| 11 | `END_SPEED` | `endSpeed` | NUMERIC | NUMBER | BigDecimal | yes | Speed at the end of the input activation to which the record pertains. (e.g. 5.2) |
| 12 | `START_LATITUDE` | `startLatitude` | COORDINATE | FLOAT | BigDecimal | yes | Latitude at the start of the input activation to which the record pertains. (e.g. -38.021014) |
| 13 | `END_LATITUDE` | `endLatitude` | COORDINATE | FLOAT | BigDecimal | yes | Latitude at the end of the input activation to which the record pertains. (e.g. -38.021014) |
| 14 | `START_LONGITUDE` | `startLongitude` | COORDINATE | FLOAT | BigDecimal | yes | Longitude at the start of the input activation to which the record pertains. (e.g. 184.894064) |
| 15 | `END_LONGITUDE` | `endLongitude` | COORDINATE | FLOAT | BigDecimal | yes | Longitude at the end of the input activation to which the record pertains. (e.g. 184.894064) |
| 16 | `DISTANCE` | `distance` | NUMERIC | NUMBER | Integer | yes | Distance accumulated while the input was active to which the record pertains. (e.g. 18) |
| 17 | `TIME_SECONDS` | `timeSeconds` | TIME (SECONDS) | NUMBER | Integer | yes | Duration of the input activation in seconds to which the record pertains. (e.g. 2366) |
| 18 | `LOAD_DATETIME` | `—` | DATETIME | TIMESTAMP_NTZ | — | — | (UTC) timestamp the record was loaded. To be used as a reference for incremental extraction |
| 19 | `SHARED_MACHINE` | `—` | BOOLEAN | BOOLEAN | — | no | Flag defining if the machine is shared by another organization Change Requests Schema View / Entity Field Change Request Complete Odata DIM_MACHINE VEHICLE_WEIGHT_TYPE Add Odata + EDC DefectHistorys - Change name to FACT_DEFECT_LOG / DefectLog Odata + EDC FACT_MACHINE_SERVICE SERVICE_DATETIME Change to SERVICE_LOCAL_DATE EDC FACT_DAILY_MACHINE_REPORT FACT_OVERSPEED_SESSION FACT_HARSH_DRIVING_EVENT FACT_MACHINE_EVENT FACT_MACHINE_MOVEMENT FACT_MACHINE_SERVICE FACT_DRIVER_LOG FACT_GEOFENCE_VISIT %SPEED% %DISTANCE% %ODOMETER% Convert to miles Odata DIM_DEFECT Add Odata + EDC FACT_GEOFENCE_VISIT Change source to v2 real time geofence visit Odata + EDC FACT_ELD_VIOLATION VEHICLE_ID MACHINE_ID Odata DIM_MACHINE PURCHASE_DATE PURCHASE_PRICE ASSET_CODE COST_CENTER Add Odata + EDC FACT_LOGBOOK_VIOLATION CREATED_DATETIME LAST_MODIFIED_DATETIME Remove Odata + EDC FACT_LOGBOOK_VIOLATION MACHINE_ID Add Odata FACT_FUEL_TRANSACTION CUSTOMER_ACCOUNT_NUMBER Add EDC FACT_DRIVER_INSPECTION MACHINE_REGISTRATION_PLATE Remove Odata + EDC FACT_DRIVER_INSPECTION DEFECTS ? DEFECT_IDS Add/Change Odata + EDC FACT_DEFECT_LOG IS_SERVICE_REPAIR Add Odata + EDC DIM_DEFECT Remove Odata + EDC FACT_VEHICLE_TRIP Add EDC LOGBOOK_EVENT login/logouts Add EDC ELD_EVENT login/logouts Add Odata + EDC FACT_HARSH_DRIVING_EVENT MAX_ACCELERATION Change + convert Odata + EDC Machines IS_RUC_VEHICLE Remove fields not applicable to region Notes * "FLEET" or "GROUP" ? * organisation_machine_id numeric needs to be changed to uuid * show non-active entities ? * meaning of common_identifier ? * allowed formats of address fields ? * organisation contact details required? (phone, email, address, fax) * usage of "third_parties" ? * remove logbook_registration_number and industry_code ? * us_dot_number only in NA * hos_cycle only NA * transaction numeric id to gid * date - fields |
