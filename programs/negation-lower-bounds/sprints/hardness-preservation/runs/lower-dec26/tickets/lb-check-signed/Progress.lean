import Std

/-!
A descending chain of Boolean circuit evaluations. Each row records the
input to one NOT at the top, on the query, and in the circuit frozen at
the top. The hypotheses below concern traces only.
-/
namespace SignedCheck

structure Row where
  top : Bool
  query : Bool
  frozen : Bool

def Same : List Row → Prop
  | [] => True
  | r :: rs => r.query = r.top ∧ Same rs

def code (get : Row → Bool) : List Row → Nat
  | [] => 0
  | r :: rs => (get r).toNat * 2 ^ rs.length + code get rs

-- Before the first changed NOT, the frozen and actual queries agree.
-- Frozen values can never exceed the corresponding values at the top.
def Prefix : List Row → Prop
  | [] => True
  | r :: rs => (r.top = false → r.frozen = false) ∧ r.query = r.frozen ∧
      (r.query = r.top → Prefix rs)

-- The fold ignores indices with a zero at the top.
def vote (out : Bool) : List Row → Bool
  | [] => out
  | r :: rs => if r.top then r.frozen && vote out rs else vote out rs

theorem bound (get : Row → Bool) (rs : List Row) : code get rs < 2 ^ rs.length := by
  induction rs with
  | nil => simp [code]
  | cons r rs ih =>
    cases h : get r <;> simp [code, h, Nat.pow_succ] <;> omega

theorem descent (rs : List Row) (ok : Prefix rs) :
    (Same rs ∧ code Row.query rs = code Row.top rs) ∨
    (¬Same rs ∧ code Row.query rs < code Row.top rs) := by
  induction rs with
  | nil => simp [Same, code]
  | cons r rs ih =>
    obtain ⟨zero, eq, more⟩ := ok
    by_cases e : r.query = r.top
    · rcases ih (more e) with ⟨same, val⟩ | ⟨diff, val⟩
      · exact Or.inl ⟨⟨e, same⟩, by simp only [code, e, val]⟩
      · exact Or.inr ⟨fun hh => diff hh.2, by simp only [code, e, Nat.add_lt_add_iff_left, val]⟩
    · have a : r.top = true := by
        cases h : r.top
        · exact False.elim (e (eq.trans ((zero h).trans h.symm)))
        · rfl
      have b : r.query = false := by cases h : r.query <;> simp_all
      refine Or.inr ⟨fun hh => e hh.1, ?_⟩
      simp only [code, a, b, Bool.toNat_false, Bool.toNat_true, Nat.zero_mul,
        Nat.zero_add, Nat.one_mul]
      exact Nat.lt_of_lt_of_le (bound _ _) (Nat.le_add_right _ _)

theorem correct (rs : List Row) (ok : Prefix rs) (out realOut : Bool)
    (agree : Same rs → out = realOut) :
    vote out rs = true ↔ Same rs ∧ realOut = true := by
  induction rs with
  | nil => simp [vote, Same, agree (by trivial)]
  | cons r rs ih =>
    obtain ⟨zero, eq, more⟩ := ok
    by_cases e : r.query = r.top
    · have step := ih (more e) (fun hh => agree ⟨e, hh⟩)
      have f := eq.symm.trans e
      cases h : r.top <;> simp [vote, Same, e, f, h, step]
    · have a : r.top = true := by
        cases h : r.top
        · exact False.elim (e (eq.trans ((zero h).trans h.symm)))
        · rfl
      have b : r.frozen = false := by cases h : r.frozen <;> simp_all
      simp [vote, Same, a, b, eq]

-- For a single draw count all changes, irrespective of their magnitudes.
def changes (rank : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => changes rank n + if rank (n + 1) = rank n then 0 else 1

theorem budget (rank : Nat → Nat) (n : Nat)
    (dec : ∀ i, i < n → rank (i+1) ≤ rank i) :
    changes rank n + rank n ≤ rank 0 := by
  induction n with
  | zero => simp [changes]
  | succ n ih =>
    have hi := ih (fun i h => dec i (by omega))
    have hd := dec n (by omega)
    rw [changes]
    split <;> omega

#print axioms descent
#print axioms correct
#print axioms budget
end SignedCheck
