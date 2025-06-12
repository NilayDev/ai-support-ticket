<?php

namespace Tests\Feature;

use Mockery;
use Tests\TestCase;
use App\Models\SupportTicket;
use Illuminate\Support\Facades\Http;

class HandleTicketTest extends TestCase
{
    protected function setUp(): void
    {
        parent::setUp();

        SupportTicket::truncate();
    }

    public function test_successful_ticket_submission()
    {
        Http::fake([
            'api.openai.com/*' => Http::response([
                'choices' => [
                    ['message' => ['content' => json_encode([
                        'category' => 'billing',
                        'answer' => 'Thank you for contacting us about billing.'
                    ])]]
                ]
            ], 200)
        ]);

        $response = $this->postJson('/api/tickets', [
            'ticket_text' => 'I have a question about my invoice.'
        ]);

        $response->assertStatus(200)
            ->assertJsonStructure(['ticket_id', 'category', 'reply']);

        $this->assertTrue(SupportTicket::where('ticket_text', 'I have a question about my invoice.')->exists());
    }

    public function test_validation_failure()
    {
        $response = $this->postJson('/api/tickets', []);

        $response->assertStatus(422)
            ->assertJsonValidationErrors(['ticket_text']);
    }

    public function test_openai_api_failure()
    {
        Http::fake([
            'api.openai.com/*' => Http::response(null, 500)
        ]);

        $response = $this->postJson('/api/tickets', [
            'ticket_text' => 'I have a problem with my account.'
        ]);

        $response->assertStatus(503)
            ->assertJson([
                'error' => 'AI service is unavailable. Please try again later.'
            ]);
    }

    public function test_invalid_json_response()
    {
        Http::fake([
            'api.openai.com/*' => Http::response([
                'choices' => [
                    ['message' => ['content' => 'this is not json']]
                ]
            ], 200)
        ]);

        $response = $this->postJson('/api/tickets', [
            'ticket_text' => 'I need help with login.'
        ]);

        $response->assertStatus(500)
            ->assertJson([
                'error' => 'Invalid response from AI service.'
            ]);
    }
}
