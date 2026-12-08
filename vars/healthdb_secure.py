#!/usr/bin/env python3

def healthdb_secure_query(
        start_time: int,
        end_time: int
) -> str:

    HEALTHDB_SECURE_QUERY = f"""
SELECT

    ROW_NUMBER() OVER ( ORDER BY location_series_data.timestamp ) AS RecordNumber,
    location_series_data.series_identifier AS SeriesId,

    strftime (
        '%Y-%m-%dT%H:%M:%SZ',
        location_series_data.timestamp + 978307200,
        'unixepoch'
    ) AS TimestampUtc,

    strftime (
        '%Y-%m-%dT%H:%M:%SZ',
        location_series_data.timestamp + 978307200,
        'unixepoch',
        'localtime'
    ) AS TimestampLocal,

    location_series_data.latitude AS Latitude,
    location_series_data.longitude AS Longitude,
    RTRIM (
        LTRIM (
            CONCAT (
                ROUND (
                    location_series_data.latitude, 6
                ),
                ',',
                ROUND (
                    location_series_data.longitude, 6
                )
            )
        )
    ) AS GpsMerged,

    location_series_data.speed AS SpeedMetersPerSec,
    location_series_data.course AS Course,
    ROUND ( location_series_data.horizontal_accuracy, 6 ) AS HorizontalAccuracy,
    ROUND ( location_series_data.vertical_accuracy, 6 ) AS VerticalAccuracy,
    location_series_data.altitude AS Altitude,

    'healthdb_secure.sqlite [location_series_data(timestamp:' || location_series_data.timestamp || ')]' AS DataSource

FROM
    location_series_data

WHERE
    location_series_data.timestamp BETWEEN {start_time} AND {end_time}

ORDER BY
    location_series_data.timestamp ASC
"""
    return HEALTHDB_SECURE_QUERY


def healthdb_secure_kml_header() -> str:
    healthdb_secure_kml_header = f"""<?xml version="1.0" encoding="UTF-8"?>
    <kml xmlns="http://www.opengis.net/kml/2.2"
      xmlns:gx="http://www.google.com/kml/ext/2.2"
      xmlns:kml="http://www.opengis.net/kml/2.2"
      xmlns:atom="http://www.w3.org/2005/Atom">
      <Document>
        <Folder>
          <name>Locations From healthdb_secure.sqlite</name>
          <open>1</open>
          <description>View All Records</description>
          <Style id="recordfolder">
            <IconStyle>
              <scale>1.5</scale>
              <Icon>
                <href>
                  https://d2gol1mk3n0ygp.cloudfront.net/tower-icons/RedTower.png
                </href>
              </Icon>
              <hotSpot x="0.5" y="0" xunits="fraction" yunits="fraction" />
            </IconStyle>
            <BalloonStyle>
              <text>
                <![CDATA[<html lang="en">
                  <head>
                    <title>Bootstrap Theme Simply Me</title>
                    <meta charset="utf-8" />
                    <meta name="author" content="@mikey_spon" />
                    <meta name="viewport" content="width=device-width, \
    height=device-height, initial-scale=1.0, minimum-scale=1.0" />
                    <meta name="robots" content="noindex" />
                    <link rel="stylesheet" \
    href="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.7/css/bootstrap.min.css" />
                    <script \
    src="https://ajax.googleapis.com/ajax/libs/jquery/3.1.1/jquery.min.js">\
    </script>
                    <script \
    src="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.7/js/bootstrap.min.js">\
    </script>
                    <style>
                      table {{table-layout:fixed;}}
                      table, th, td {{border: 1px solid #000; border-collapse:\
    collapse; word-wrap:break-word;}}
                      th, td {{padding:4px; text-align:left;}}
                      table#t01 tr:nth-child(even) {{background-color:#A3A4A4;}}
                      table#t01 tr:nth-child(odd) {{background-color:#FFF;}}
                      table#t01 th {{background-color:grey; color:#FFF;}}
                      table thead tr th {{background-color:#474E5D; color:#FFF; \
    padding:4px 8px;}}
                      th.heading {{width:100%;}}
                      td.heading {{background-color:#474E5D; color:#FFF; \
    font-size:1.15em; font-weight:bold; padding:5px 8px; width:40%;}}
                      td.data {{font-size:1.15em; padding:5px 8px; width:60%;}}
                    </style>
                  </head>
                  <body>
                    <table cellpadding="3" cellspacing="3" bgcolor="#FFF">
                      <thead>
                        <tr>
                          <th class="heading" id="record_id" colspan="2">
                            <h4>Record No.: $[RecordNumber]</h4>
                          </th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                            <td class="heading">Series ID</td>
                            <td class="data">$[SeriesId]</td>
                        </tr>
                        <tr>
                          <td class="heading">Date/Time (UTC)</td>
                          <td class="data">$[TimestampUtc]</td>
                        </tr>
                        <tr>
                          <td class="heading">Date/Time (Local)</td>
                          <td class="data">$[TimestampLocal]</td>
                        </tr>
                        <tr>
                          <td class="heading">Latitude</td>
                          <td class="data">$[Latitude]</td>
                        </tr>
                        <tr>
                          <td class="heading">Longitude</td>
                          <td class="data">$[Longitude]</td>
                        </tr>
                        <tr>
                          <td class="heading">Combined GPS</td>
                          <td class="data">$[GpsMerged]</td>
                        </tr>
                        <tr>
                          <td class="heading">Speed (Meters/sec)</td>
                          <td class="data">$[SpeedMetersPerSec]</td>
                        </tr>
                        <tr>
                          <td class="heading">Course</td>
                          <td class="data">$[Course]</td>
                        </tr>
                        <tr>
                          <td class="heading">Horiz. Accuracy</td>
                          <td class="data">$[HorizontalAccuracy]</td>
                        </tr>
                        <tr>
                          <td class="heading">Vertical Accuracy</td>
                          <td class="data">$[VerticalAccuracy]</td>
                        </tr>
                        <tr>
                          <td class="heading">Altitude</td>
                          <td class="data">$[Altitude]</td>
                        <tr>
                          <td class="heading">Record Source</td>
                          <td class="data">
                            <b>Table:</b><br/>
                            $[DataSource]
                          </td>
                        </tr>
                      </tbody>
                    </table>
                  </body>
                </html>]]>
              </text>
              <bgColor>501400B4</bgColor>
            </BalloonStyle>
            <ListStyle>
              <ItemIcon>
                <href>
                  https://d2gol1mk3n0ygp.cloudfront.net/tower-icons/RedTower.png
                </href>
              </ItemIcon>
            </ListStyle>
          </Style>
    """
    return healthdb_secure_kml_header


def healthdb_secure_kml_body(
        record: str,
        series_id: str,
        utc_time: str,
        local_time: str,
        latitude: int,
        longitude: int,
        gps_merged: str,
        speed_meters_per_sec: str,
        course: str,
        horiz_accuracy: str,
        vert_accuracy: str,
        altitude: str,
        data_source: str
) -> None:
    file_body = f"""
        <Placemark>
        <name>{str(record).zfill(6)}</name>
        <visibility>1</visibility>
        <description>
            <![CDATA[
            <p style="color:green">{utc_time[0:10]} at {utc_time[11:19]} UTC<br />
            [{latitude:.6f}, {longitude:.6f}]</p>
            ]]>
        </description>
        <LookAt>
            <longitude>{longitude}</longitude>
            <latitude>{latitude}</latitude>
            <altitude>0</altitude>
            <heading>{course}</heading>
            <tilt>0</tilt>
            <range>{horiz_accuracy}</range>
        </LookAt>
        <TimeStamp>
            <when>{utc_time}</when>
        </TimeStamp>
        <styleUrl>#recordfolder</styleUrl>
        <ExtendedData>
            <Data name="RecordNumber">
                <value>{str(record).zfill(6)}</value>
            </Data>
            <Data name="SeriesId">
                <value>{series_id}</value>
            </Data>
            <Data name="TimestampUtc">
                <value>{utc_time}</value>
            </Data>
            <Data name="TimestampLocal">
                <value>{local_time}</value>
            </Data>
            <Data name="Latitude">
                <value>{latitude:.6f}</value>
            </Data>
            <Data name="Longitude">
                <value>{longitude:.6f}</value>
            </Data>
            <Data name="GpsMerged">
                <value>{gps_merged}</value>
            </Data>
            <Data name="SpeedMetersPerSec">
                <value>{speed_meters_per_sec} mps</value>
            </Data>
            <Data name="Course">
                <value>{course}</value>
            </Data>
            <Data name="HorizontalAccuracy">
                <value>{horiz_accuracy} meters</value>
            </Data>
            <Data name="VerticalAccuracy">
                <value>{vert_accuracy} meters</value>
            </Data>
            <Data name="Altitude">
                <value>{altitude}</value>
            </Data>
            <Data name="DataSource">
                <value>{data_source}</value>
            </Data>
        </ExtendedData>
        <Point>
            <coordinates>{longitude},{latitude},0</coordinates>
        </Point>
        </Placemark>\n"""

    return file_body
