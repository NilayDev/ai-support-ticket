<?php

use App\Http\Controllers\SupportTicketController;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

Route::post('/tickets', [SupportTicketController::class, 'handleTicket']);
