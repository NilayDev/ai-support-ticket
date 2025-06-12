<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class SupportTicket extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'support_tickets';

    protected $fillable = ['ticket_text', 'category', 'generated_reply'];
}
