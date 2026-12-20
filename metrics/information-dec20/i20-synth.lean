import Std

/-! A finite prefix of the marked arrival stream is enough once all marks
have appeared. Removing later copies preserves first hits even when the
decoder predicate is chosen using the encoder hit. -/
namespace Synth
variable {α : Type} [DecidableEq α]

def firsts : List α → List α
  | [] => []
  | a :: t => a :: (firsts t).filter (· != a)

theorem marks (a : α) (s : List α) : a ∈ firsts s ↔ a ∈ s := by
  induction s with
  | nil => simp [firsts]
  | cons b t ih =>
    by_cases h : a = b <;> simp [firsts, ih, h]

theorem once (s : List α) : (firsts s).Nodup := by
  induction s with
  | nil => simp [firsts]
  | cons a t ih =>
    rw [firsts, List.nodup_cons]
    exact ⟨by simp, ih.filter _⟩

theorem firstHit (s : List α) (p : α → Bool) :
    (firsts s).find? p = s.find? p := by
  induction s with
  | nil => rfl
  | cons a t ih =>
    rw [firsts, List.find?_cons, List.find?_cons]
    cases h : p a with
    | true => rfl
    | false =>
      simp only [List.find?_filter]
      have he : (fun b => decide ((b != a) = true ∧ p b = true)) = p := by
        funext b
        by_cases hb : b = a <;> simp [hb, h]
      rw [he, ih]

def pairOfHits (s : List α) (encode : α → Bool) (decode : α → α → Bool) :=
  let u := s.find? encode
  (u, u.bind fun a => s.find? (decode a))

theorem samePair (s : List α) (encode : α → Bool) (decode : α → α → Bool) :
    pairOfHits (firsts s) encode decode = pairOfHits s encode decode := by
  simp only [pairOfHits, firstHit]

#print axioms marks
#print axioms once
#print axioms samePair
end Synth
