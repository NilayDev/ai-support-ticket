<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\SupportTicket;
use Illuminate\Support\Facades\Log;
use Illuminate\Support\Facades\Http;

class SupportTicketController extends Controller
{
    public function handleTicket(Request $request)
    {
        $request->validate([
            'ticket_text' => 'required|string',
        ]);

        $ticketText = $request->input('ticket_text');

        $valid_categories = [
            "billing",
            "technical",
            "content",
            "scheduling",
            "cancellation",
            "feedback",
            "account",
            "password",
            "coach",
            "membership"
        ];

        $system_prompt = "You are a precise support ticket classification and response system. 
                    Your goal is to analyze the user's ticket and respond with a JSON object with two keys: 'category' and 'answer'. 
                    The 'category' value MUST be one of the following exact strings: " . implode(",", $valid_categories) . ". 
                    The 'answer' value should be a helpful first-reply based on the ticket's content.";

        $response = Http::withToken(env('OPENAI_API_KEY'))->post('https://api.openai.com/v1/chat/completions', [
            'model' => env('OPENAI_MODEL_ID'),
            'messages' => [
                ['role' => 'system', 'content' => $system_prompt],
                ['role' => 'user', 'content' => $ticketText],
            ],
            'temperature' => 0.5,
        ]);

        if (!$response->successful()) {
            return response()->json([
                'error' => 'AI service is unavailable. Please try again later.',
            ], 503);
        }

        $aiContent = $response['choices'][0]['message']['content'] ?? null;
        $aiData = json_decode($aiContent, true);

        if (json_last_error() !== JSON_ERROR_NONE || !isset($aiData['category'], $aiData['answer'])) {
            return response()->json([
                'error' => 'Invalid response from AI service.',
            ], 500);
        }

        $category = $aiData['category'];
        $reply = $aiData['answer'];

        try {
            $ticket = SupportTicket::create([
                'ticket_text' => $ticketText,
                'category' => $category,
                'generated_reply' => $reply,
            ]);
        } catch (\Exception $e) {
            Log::error($e->getMessage());
            return response()->json([
                'error' => 'Could not save ticket. Please try again later.',
            ], 500);
        }

        return response()->json([
            'ticket_id' => $ticket->id,
            'category' => $category,
            'reply' => $reply,
        ]);
    }
}
