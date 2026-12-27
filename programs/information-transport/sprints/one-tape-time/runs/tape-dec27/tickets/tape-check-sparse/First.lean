/- Exact erasure arithmetic for a fixed sequence of donor visits.
   A submit carries the bit the local path expects. Omit silent actions.
   The same call may see bits from many visits. -/
namespace FirstReplies

abbrev Word := List Bool
abbrev Call := Word × Bool

inductive Action where
  | put : Bool → Action
  | ask : Bool → Action

abbrev Visit := List Action

def calls : Word → Visit → List Call
  | _, [] => []
  | w, .put b :: v => calls (w ++ [b]) v
  | w, .ask b :: v => (w, b) :: calls [] v

def pending : Word → Visit → Word
  | w, [] => w
  | w, .put b :: v => pending (w ++ [b]) v
  | _, .ask _ :: v => pending [] v

def ok (P : Word → Bool) (l : List Call) : Prop :=
  ∀ c ∈ l, P c.1 = c.2

/-- Only the first query can depend on the word at entry.
    The remaining submitted words, including empty ones, agree exactly. -/
theorem afterFirst (v : Visit) (u w : Word) :
    (calls u v).drop 1 = (calls w v).drop 1 := by
  induction v generalizing u w with
  | nil => rfl
  | cons a v ih =>
    cases a with
    | put b => exact ih (u ++ [b]) (w ++ [b])
    | ask => rfl

theorem endWord (v : Visit) (u w : Word) (submitted : calls w v ≠ []) :
    pending u v = pending w v := by
  induction v generalizing u w with
  | nil => exact (submitted rfl).elim
  | cons a v ih =>
    cases a with
    | put b => exact ih (u ++ [b]) (w ++ [b]) submitted
    | ask => rfl

/- Pair a visit with its original donor's incoming word. This auxiliary
   word is a proof witness, never a field sent in the record. -/
abbrev Plan := List (Word × Visit)

def replay : Word → Plan → List Call
  | _, [] => []
  | u, (_, v) :: rest => calls u v ++ replay (pending u v) rest

def tracked : Word → Plan → List Call
  | _, [] => []
  | u, (_, v) :: rest => (calls u v).take 1 ++ tracked (pending u v) rest

def donorOK (P : Word → Bool) (s : Plan) : Prop :=
  ∀ e ∈ s, ok P (calls e.1 e.2)

theorem ok_append (P : Word → Bool) (a b : List Call) :
    ok P (a ++ b) ↔ ok P a ∧ ok P b := by
  simp [ok, List.mem_append, or_imp, forall_and]

/-- Arbitrary selected visits, including visits from donors with differing
    durations and local query counts. Proving the tracked replies suffices. -/
theorem replayOK (P : Word → Bool) (s : Plan) (u : Word)
    (valid : donorOK P s) (agrees : ok P (tracked u s)) :
    ok P (replay u s) := by
  induction s generalizing u with
  | nil => exact agrees
  | cons a s ih =>
    obtain ⟨w,v⟩ := a
    rw [tracked, ok_append] at agrees
    rw [replay, ok_append]
    have hv : ok P (calls w v) := valid (w,v) (by simp)
    refine ⟨?_, ih _ (fun e he => valid e (List.mem_cons_of_mem _ he)) agrees.2⟩
    have good : ok P ((calls u v).take 1 ++ (calls u v).drop 1) := by
      rw [ok_append, afterFirst v u w]
      exact ⟨agrees.1, fun c hc => hv c (List.mem_of_mem_drop hc)⟩
    rwa [List.take_append_drop] at good

def bits (a : List Call) : Nat := (a.map (fun c => c.1.length)).sum

private theorem sumAppend (a b : List Nat) : (a ++ b).sum = a.sum + b.sum := by
  induction a with
  | nil => simp
  | cons i a ih => simp [ih, Nat.add_assoc]

theorem budget (s : Plan) (u : Word) :
    (tracked u s).length ≤ s.length ∧ bits (tracked u s) ≤ bits (replay u s) := by
  induction s generalizing u with
  | nil => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | cons a s ih =>
    obtain ⟨w,v⟩ := a
    obtain ⟨hlen,hbits⟩ := ih (pending u v)
    rw [tracked, replay, List.length_append, List.length_take, List.length_cons]
    refine ⟨by omega, ?_⟩
    simp only [bits, List.map_append, sumAppend] at hbits ⊢
    apply Nat.add_le_add _ hbits
    cases calls u v with
    | nil => exact Nat.le_refl _
    | cons head rest => simp

#print axioms afterFirst
#print axioms endWord
#print axioms replayOK
#print axioms budget

end FirstReplies
