// src/components/chat-widget.tsx

"use client"

import React, { useState, useRef, useEffect } from "react"
import ReactMarkdown from "react-markdown"

type Source = { source: string; snippet: string }
type Message = { role: "user" | "assistant"; text: string; sources?: Source[]}

const API_URL = process.env.NEXT_PUBLIC_CHATBOT_URL

export function ChatWidget() {
    const [open, setOpen] = useState(false)
    const [input, setInput] = useState("")
    const [loading, setLoading] = useState(false)
    const [messages, setMessages] = useState<Message[]>([
        {
            role: "assistant",
            text: "Hi! Ask me about Ariel's projects, skills or experience.",
        },
    ]) 
    const endRef = useRef<HTMLDivElement>(null)

    useEffect(() => {
        endRef.current?.scrollIntoView({ behavior: "smooth" })
    }, [messages, open])

    async function send(e: React.SyntheticEvent<HTMLFormElement>) {
        e.preventDefault()
        const message = input.trim()
        if (!message || loading) return
        setInput("")
        setMessages((m) => [...m, { role: "user", text: message}])
        setLoading(true)
        try {
            const res = await fetch(`${API_URL}/chat`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({message}),
            })
            if (res.status === 429) {
                throw new Error("You're sending messages too fast. Try again in a minute.")
            }
            if (!res.ok) throw new Error("Something went wrong. Please try again.")
            const data = await res.json()
            setMessages((m) => [
                ...m,
                { role: "assistant", text: data.answer, sources: data.sources },
            ])
        } catch (err) {
            const text =
            err instanceof Error && err.message 
                ? err.message
                : "Could not reach the chatbot."
            setMessages((m) => [...m, {role: "assistant", text }])
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="fixed bottom-4 right-4 z-50">
            {open && (
                <div className="mb-3 flex h-[28rem] w-[22rem] max-w-[calc(100vw-2rem)] flex-col overflow-hidden rounded-xl border bg-background shadow-lg">
                    <div className="flex items-center justify-between border-b px-4 py-3">
                        <span className="text-sm font-semibold">
                            Ask about Ariel
                        </span>
                        <button
                        onClick={() => setOpen(false)}
                        aria-label="Close chat"
                        className="text-muted-foreground hover:text-foreground">
                            X
                        </button>
                    </div>
                    <div className="flex-1 space-y-3 overflow-y-auto p-4 text-sm">
                        {messages.map((m, i) => (
                            <div
                                key={i}
                                className={m.role === "user" ? "text-right" : "text-left"}>
                                    <div
                                        className={
                                            "inline-block max-w-[85%] whitespace-pre-wrap rounded-lg px-3 py-2 " +
                                            (m.role ==="user"
                                                ? "bg-primary text-primary-foreground"
                                                : "bg-muted")
                                        }
                                    >
                                        {m.role === "user" ? (
                                            m.text
                                        ) : (
                                            <ReactMarkdown
                                                components={{
                                                    h2: ({ children }) => (
                                                        <h2 className="mt-2 text-xs font-semibold uppercase tracking-wide text-muted-foreground first:mt-0">
                                                            {children}
                                                        </h2>
                                                    ),
                                                    p: ({ children }) => <p className="mt-1">{children}</p>,
                                                    ul: ({ children }) => (
                                                        <ul className="mt-1 list-disc space-y-1 pl-4">{children}</ul>
                                                    ),
                                                }}
                                            >
                                                {m.text}
                                            </ReactMarkdown>
                                        )}
                                    </div>
                            </div>
                        ))}
                        {loading && (
                            <div className="text-muted-foreground">Thinking...</div>
                        )}
                        <div ref={endRef}/>
                    </div>
                    <form onSubmit={send} className="flex gap-2 border-t p-3">
                        <input
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            maxLength={500}
                            placeholder="ask a question..."
                            className="flex-1 rounded-md border bg-background px-3 py-2 text-sm"
                            />
                            <button
                                type="submit"
                                disabled={loading}
                                className="rounded-md bg-primary px-3 py-2 text-sm text-primary-foreground disabled:opacity-50"
                            >
                            Send
                            </button>
                    </form>
                </div>
            )}
            <button
                onClick={() => setOpen((o) => !o)}
                aria-label="Toggle chat"
                className="ml-auto flex h-12 w-12 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-lg"
            >
            💬
            </button>
        </div>
    )
}