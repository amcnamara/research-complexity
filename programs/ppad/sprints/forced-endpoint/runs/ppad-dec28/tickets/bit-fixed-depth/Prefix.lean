import Std

/- Fix all printed slots. The ith rule for a given input x reads earlier
   trace positions only. This includes literal input-copy rules. -/
namespace PrefixTest

abbrev Tape := Nat → Bool
variable {X : Type} (rule : X → Nat → Tape → Bool)
def Earlier := ∀ (x : X) (i : Nat) (a b : Tape),
    (∀ j, j < i → a j = b j) → rule x i a = rule x i b
def Valid (x : X) (k : Nat) (a : Tape) :=
    ∀ i, a i = if i < k then rule x i a else false
def cut (k : Nat) (a : Tape) : Tape := fun i => if i < k then a i else false
def append (x : X) (k : Nat) (a : Tape) : Tape :=
    fun i => if i = k then rule x k a else a i

variable {rule} {x : X} {k q : Nat} {a t : Tape}

private theorem agree (e : Earlier rule) (v : Valid rule x k a)
    (f : Valid rule x q t) (le : k ≤ q) : ∀ i, i < k → a i = t i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro h
    have r := e x i a t fun j hj => ih j hj (Nat.lt_trans hj h)
    exact ((v i).trans (if_pos h)).trans
      (r.trans ((f i).trans (if_pos (Nat.lt_of_lt_of_le h le))).symm)

theorem exact_prefix (e : Earlier rule) (f : Valid rule x q t)
    (le : k ≤ q) : Valid rule x k a ↔ a = cut k t := by
  constructor
  · intro v
    funext i
    by_cases h : i < k
    · simpa [cut, h] using agree e v f le i h
    · simpa [cut, h] using v i
  · rintro rfl i
    by_cases h : i < k
    · rw [if_pos h]
      have r := e x i (cut k t) t (fun j hj => by simp [cut, Nat.lt_trans hj h])
      simpa [cut, h, r] using (f i).trans (if_pos (Nat.lt_of_lt_of_le h le))
    · simp [cut, h]

theorem extend (e : Earlier rule) (f : Valid rule x q t)
    (h : k < q) :
    append rule x k (cut k t) = cut (k+1) t := by
  funext i
  by_cases hk : i = k
  · subst i
    have r := e x k (cut k t) t fun j hj => by simp [cut, hj]
    simp only [append, if_pos rfl, r]
    simpa [cut] using ((f k).trans (if_pos h)).symm
  · have d : i < k+1 ↔ i < k := by omega
    simp [append, hk, cut, d]

theorem erase (k : Nat) (t : Tape) :
    cut k (cut (k+1) t) = cut k t := by
  funext i
  by_cases h : i < k
  · simp [cut, h, Nat.lt_succ_of_lt h]
  · simp [cut, h]

#print axioms exact_prefix
#print axioms extend
#print axioms erase
end PrefixTest
