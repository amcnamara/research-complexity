import Std

/- Rows are indexed from zero through last. The row after an adjacent
   1 to 0 change is the first one counted in the new run. -/
namespace RunChain

abbrev Wire := Nat → Bool

def falls (f : Wire) : Nat → Nat
  | 0 => 0
  | i+1 => falls f i + (if f i && !f (i+1) then 1 else 0)

def score (f : Wire) (i : Nat) := 2 * falls f i + (f i).toNat

theorem scoreStep (f : Wire) (i : Nat) :
    score f (i+1) = score f i + (if f i = f (i+1) then 0 else 1) := by
  simp only [score, falls]
  cases f i <;> cases f (i+1) <;> simp <;> omega

theorem scoreMono (f : Wire) {i j : Nat} (h : i ≤ j) : score f i ≤ score f j := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => rw [scoreStep]; omega

private theorem previous (z : Nat → Nat) {i n : Nat} (h : i ≤ n)
    (inc : ∀ j, j < n → z j < z (j+1)) : z i ≤ z n := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step j h ih =>
    exact Nat.le_trans (ih fun k hk => inc k (by omega)) (Nat.le_of_lt (inc _ (by omega)))

-- Any increasing row test, including the empty one, is a single cut
-- of z. cap is strictly beyond every attained code.
theorem oneCut (z : Nat → Nat) (f : Wire) (last cap s : Nat)
    (inc : ∀ i, i < last → z i < z (i+1))
    (top : z last < cap) :
    ∃ b ≤ cap, ∀ i ≤ last, b ≤ z i ↔ s ≤ score f i := by
  induction last with
  | zero =>
    by_cases h : s ≤ score f 0
    · exact ⟨z 0, by omega, fun i hi => by rw [show i = 0 by omega]; omega⟩
    · exact ⟨cap, by omega, fun i hi => by rw [show i = 0 by omega]; omega⟩
  | succ n ih =>
    have next := inc n (by omega)
    obtain ⟨b,hb,cut⟩ := ih (fun i hi => inc i (by omega)) (by omega)
    by_cases h : s ≤ score f (n+1)
    · refine ⟨min b (z (n+1)), by omega, fun i hi => ?_⟩
      by_cases eq : i = n+1
      · subst i; omega
      · have hin : i ≤ n := by omega
        have small := previous z hin (fun j hj => inc j (by omega))
        have := cut i hin
        omega
    · refine ⟨cap, by omega, fun i hi => ?_⟩
      have low := scoreMono f hi
      by_cases eq : i = n+1
      · subst i; omega
      · have hin : i ≤ n := by omega
        have small := previous z hin (fun j hj => inc j (by omega))
        omega

-- The least necessary rank along this list. Any nondecreasing rank
-- that keeps f nondecreasing on equal-rank neighbours dominates falls.
def respects (last : Nat) (r : Nat → Nat) (x : Wire) : Prop :=
  ∀ i, i < last → r i = r (i+1) → x i = true → x (i+1) = true

theorem least (f : Wire) (r : Nat → Nat) (last : Nat)
    (mono : ∀ i, i < last → r i ≤ r (i+1)) (safe : respects last r f) :
    ∀ i ≤ last, falls f i ≤ r i := by
  intro i hi
  induction i with
  | zero => simp [falls]
  | succ i ih =>
    have old := ih (by omega)
    have h := mono i (by omega)
    have g := safe i (by omega)
    rw [falls]
    cases a : f i <;> cases b : f (i+1) <;> simp [a,b] at g ⊢ <;> omega

-- New wires are appended in a topological listing, most recent first.
-- Suffix contains constants as well as every allowed input column.
inductive DAG (last : Nat) : Nat → List Wire → Prop where
  | empty : DAG last 0 []
  | suffix {k ws x} (d : DAG last k ws)
      (h : ∀ i, i < last → x i = true → x (i+1) = true) : DAG last k (x :: ws)
  | meet {k ws x y} (d : DAG last k ws) (a : x ∈ ws) (b : y ∈ ws) :
      DAG last k ((fun i => x i && y i) :: ws)
  | join {k ws x y} (d : DAG last k ws) (a : x ∈ ws) (b : y ∈ ws) :
      DAG last k ((fun i => x i || y i) :: ws)
  | neg {k ws x} (d : DAG last k ws) (a : x ∈ ws) :
      DAG last (k+1) ((fun i => !x i) :: ws)

theorem encode {last k ws} (d : DAG last k ws) :
    ∃ r : Nat → Nat, (∀ i, r i < 2^k) ∧
      (∀ i, i < last → r i ≤ r (i+1)) ∧ ∀ x ∈ ws, respects last r x := by
  induction d with
  | empty => exact ⟨fun _ => 0, by simp, by simp, by simp⟩
  | suffix _ h ih =>
    obtain ⟨r, bound, inc, safe⟩ := ih
    refine ⟨r, bound, inc, fun y hy => ?_⟩
    rcases List.mem_cons.mp hy with rfl | mem
    · exact fun i hi _ => h i hi
    · exact safe y mem
  | meet _ a b ih =>
    obtain ⟨r, bound, inc, safe⟩ := ih
    refine ⟨r, bound, inc, fun y hy => ?_⟩
    rcases List.mem_cons.mp hy with rfl | mem
    · intro i hi eq
      simp only [Bool.and_eq_true]
      exact fun h => ⟨safe _ a i hi eq h.1, safe _ b i hi eq h.2⟩
    · exact safe y mem
  | join _ a b ih =>
    obtain ⟨r, bound, inc, safe⟩ := ih
    refine ⟨r, bound, inc, fun y hy => ?_⟩
    rcases List.mem_cons.mp hy with rfl | mem
    · intro i hi eq
      simp only [Bool.or_eq_true]
      exact Or.imp (safe _ a i hi eq) (safe _ b i hi eq)
    · exact safe y mem
  | @neg k ws x _ a ih =>
    obtain ⟨r, bound, inc, safe⟩ := ih
    have bit (v : Bool) : v.toNat ≤ 1 := by cases v <;> decide
    refine ⟨fun i => 2*r i + (x i).toNat, ?_, ?_, ?_⟩
    · intro i
      change 2*r i + (x i).toNat < 2^(k+1)
      rw [Nat.pow_succ]
      have base := bound i
      have low := bit (x i)
      omega
    · intro i hi
      have h := inc i hi
      have g := safe _ a i hi
      cases e : x i <;> cases f : x (i+1) <;> simp [e,f] at g ⊢ <;> omega
    · intro y hy i hi eq
      change 2*r i + (x i).toNat = 2*r (i+1) + (x (i+1)).toNat at eq
      have same : r i = r (i+1) := by
        have u := bit (x i)
        have v := bit (x (i+1))
        omega
      rcases List.mem_cons.mp hy with rfl | mem
      · cases e : x i <;> cases f : x (i+1) <;> simp [e,f] at eq ⊢ <;> omega
      · exact safe y mem i hi same

theorem lower {last k ws f} (d : DAG last k ws) (out : f ∈ ws) :
    falls f last + 1 ≤ 2^k := by
  obtain ⟨r, bound, inc, safe⟩ := encode d
  exact Nat.succ_le_of_lt (Nat.lt_of_le_of_lt
    (least f r last inc (safe f out) last (Nat.le_refl _)) (bound last))

#print axioms scoreStep
#print axioms oneCut
#print axioms lower
end RunChain
