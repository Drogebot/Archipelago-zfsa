<?php
$file = file_get_contents("static_logic.py");

$matches = [];
preg_match_all('/BASE_LOCATION_OFFSET\\+\\d+/m', $file, $matches, PREG_SET_ORDER, 0);

echo count($matches)."\r\n";

for($i = 0; $i < count($matches); $i++)
{
	$file = preg_replace('/BASE_LOCATION_OFFSET\\+\\d+/m', "BASE_LOCATION_TESFFO+{$i}", $file, 1);
}
$file = preg_replace('/BASE_LOCATION_TESFFO/m', "BASE_LOCATION_OFFSET", $file);

file_put_contents("static_logic.py", $file);



$file = file_get_contents("items.py");

$matches = [];
preg_match_all('/BASE_ITEM_OFFSET\\+\\d+/m', $file, $matches, PREG_SET_ORDER, 0);

echo count($matches)."\r\n";

for($i = 0; $i < count($matches); $i++)
{
	$file = preg_replace('/BASE_ITEM_OFFSET\\+\\d+/m', "BASE_ITEM_TESFFO+{$i}", $file, 1);
}
$file = preg_replace('/BASE_ITEM_TESFFO/m', "BASE_ITEM_OFFSET", $file);

file_put_contents("items.py", $file);
