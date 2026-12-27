import Std

/-!
A semantic gate-list model of the two outer bases. The environment is a predicate
on wires available so far. Each step pays for one physical gate, independently of
how many later steps read its output. An unchanged wire can always be reused.
No imported MCSP development or external theorem is assumed by the model.
-/
namespace ChargeSplit

abbrev Table (N : Nat) := Fin N → Bool
abbrev Wire (N : Nat) := Table N → Bool
abbrev Env (N : Nat) := Wire N → Prop

variable {N : Nat}

def raw : Env N := fun f => ∃ i : Fin N, f = fun x => x i

def extend (P : Env N) (f : Wire N) : Env N := fun g => P g ∨ g = f

def pairOp (a : Bool) (x y : Bool) := if a then x && y else x || y

/-- Counts in order are binary gates, NOTs, constants. -/
inductive DM : Env N → Wire N → Nat → Nat → Nat → Prop where
  | out {P f} (h : P f) : DM P f 0 0 0
  | const {P f b q c} (v : Bool) (d : DM (extend P (fun _ => v)) f b q c) :
      DM P f b q (c + 1)
  | neg {P f b q c g} (hg : P g) (d : DM (extend P (fun x => !(g x))) f b q c) :
      DM P f b (q + 1) c
  | pair {P f b q c g h} (a : Bool) (hg : P g) (hh : P h)
      (d : DM (extend P (fun x => pairOp a (g x) (h x))) f b q c) :
      DM P f (b + 1) q c

/-- Identity, complement and both constants are the possible output predicates. -/
def Read (P : Env N) (f : Wire N) :=
  ∃ g, P g ∧ ∃ u : Bool → Bool, ∀ x, f x = u (g x)

/-- A full-binary gate costs one. Only the unary predicate at the end is free. -/
inductive B2 : Env N → Wire N → Nat → Prop where
  | out {P f} (h : Read P f) : B2 P f 0
  | gate {P f b g h} (op : Bool → Bool → Bool) (hg : P g) (hh : P h)
      (d : B2 (extend P (fun x => op (g x) (h x))) f b) : B2 P f (b + 1)

variable {P Q : Env N} {f : Wire N} {b q c : Nat}

theorem absorb (d : DM P f b q c) (live : ∃ g, Q g)
    (link : ∀ g, P g → Read Q g) : B2 Q f b := by
  induction d generalizing Q with
  | out h => exact .out (link _ h)
  | const v _ ih =>
      apply ih live
      rintro g (old | rfl)
      · exact link _ old
      · obtain ⟨w, hw⟩ := live
        exact ⟨w, hw, fun _ => v, fun _ => rfl⟩
  | neg hg _ ih =>
      apply ih live
      rintro g (old | rfl)
      · exact link _ old
      · obtain ⟨w, hw, u, hu⟩ := link _ hg
        exact ⟨w, hw, fun z => !u z, fun x => congrArg Bool.not (hu x)⟩
  | pair a hg hh _ ih =>
      obtain ⟨w, hw, u, hu⟩ := link _ hg
      obtain ⟨v, hv, t, ht⟩ := link _ hh
      apply B2.gate (fun x y => pairOp a (u x) (t y)) hw hv
      apply ih ⟨w, Or.inl hw⟩
      rintro g (old | rfl)
      · obtain ⟨r, hr, z, hz⟩ := link _ old
        exact ⟨r, Or.inl hr, z, hz⟩
      · exact ⟨_, Or.inr rfl, id, fun x => by simp only [id_eq, hu x, ht x]⟩

def Rising (P : Env N) (x y : Table N) :=
  ∀ g, P g → g x = true → g y = true

def Ranked (P : Env N) (f : Wire N) (q : Nat) :=
  ∃ r : Table N → Nat, (∀ x, r x < 2 ^ q) ∧
    ∀ x y, Rising P x y → r x ≤ r y ∧ (r x = r y → f x = true → f y = true)

private theorem liftRank {g : Wire N}
    (m : ∀ x y, Rising P x y → g x = true → g y = true)
    (d : Ranked (extend P g) f q) : Ranked P f q := by
  obtain ⟨r, bound, inc⟩ := d
  refine ⟨r, bound, fun x y h => inc x y ?_⟩
  rintro w (old | rfl)
  · exact h w old
  · exact m x y h

/-- Markov's descent rank. Earlier NOT inputs are more significant. -/
theorem rank (d : DM P f b q c) : Ranked P f q := by
  induction d with
  | out h => exact ⟨fun _ => 0, fun _ => by simp, fun _ _ le => ⟨Nat.le_refl _, fun _ => le _ h⟩⟩
  | const v _ ih => exact liftRank (g := fun _ => v) (fun _ _ _ he => he) ih
  | pair a hg hh _ ih =>
      apply liftRank _ ih
      intro x y h
      have h1 := h _ hg
      have h2 := h _ hh
      cases a <;> simp [pairOp]
      · exact Or.imp h1 h2
      · exact fun e₁ e₂ => ⟨h1 e₁, h2 e₂⟩
  | @neg P f b q c g hg _ ih =>
      obtain ⟨r, bound, inc⟩ := ih
      refine ⟨fun x => (if g x then 2 ^ q else 0) + r x, ?_, ?_⟩
      · intro x
        have := bound x
        simp only [Nat.pow_succ]
        split <;> omega
      · intro x y h
        by_cases he : g x = g y
        · have hext : Rising (extend P (fun z => !(g z))) x y := by
            rintro w (old | rfl)
            · exact h w old
            · simp only [he, imp_self]
          obtain ⟨le, eq⟩ := inc x y hext
          simp only [he]
          exact ⟨Nat.add_le_add_left le _, fun hxy => eq (Nat.add_left_cancel hxy)⟩
        · have h1 := h _ hg
          have hx : g x = false := by cases ex : g x <;> simp_all
          have hy : g y = true := by cases ey : g y <;> simp_all
          have := bound x
          simp only [hx, hy, Bool.false_eq_true, if_false, if_true]
          omega

/-- Order the coordinates from the highest address down. -/
def first (N a : Nat) : Table N := fun j => decide (j.val < a)

/-- Fewer than 2^w accepting tables, stated without a cardinality library. -/
def Sparse (f : Wire N) (w : Nat) :=
  ∀ e : Fin (2 ^ w) → Table N, (∀ i j, e i = e j → i = j) → ¬∀ i, f (e i) = true

private def block (N a w : Nat) (i : Fin (2 ^ w)) : Table N := fun j =>
  if j.val < a then true else if j.val < a + w then i.val.testBit (j.val - a) else false

private theorem blockInj (a w : Nat) (h : a + w ≤ N) (i j : Fin (2 ^ w))
    (e : block N a w i = block N a w j) : i = j := by
  apply Fin.ext
  apply Nat.eq_of_testBit_eq
  intro k
  by_cases hk : k < w
  · have he := congrFun e ⟨a + k, by omega⟩
    simpa [block, hk, show ¬ a + k < a by omega, show a + k - a = k by omega] using he
  · have b : 2 ^ w ≤ 2 ^ k := Nat.pow_le_pow_right (by decide) (by omega)
    rw [Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le i.isLt b),
        Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le j.isLt b)]

private theorem risingRaw {x y : Table N} (le : ∀ j, x j = true → y j = true) :
    Rising raw x y := by
  rintro _ ⟨i, rfl⟩
  exact le i

/-- Each full block creates a new rise of the same physical NOT transcript. -/
theorem blocks {w : Nat} (d : Ranked raw f q) (s : Sparse f w)
    (yes : ∀ a ≤ N, f (first N a) = true) : N / w < 2 ^ q := by
  obtain ⟨r, bound, inc⟩ := d
  have step (a : Nat) (h : a + w ≤ N) : r (first N a) < r (first N (a + w)) := by
    apply Nat.lt_of_not_ge
    intro reverse
    apply s (block N a w) (blockInj a w h)
    intro i
    have lo : Rising raw (first N a) (block N a w i) := by
      apply risingRaw
      intro j hj
      have lt : j.val < a := of_decide_eq_true hj
      simp [block, lt]
    have hi : Rising raw (block N a w i) (first N (a + w)) := by
      apply risingRaw
      intro j hj
      by_cases lt : j.val < a + w
      · exact decide_eq_true lt
      · simp [block, lt, show ¬ j.val < a by omega] at hj
    obtain ⟨le, up⟩ := inc _ _ lo
    exact up (Nat.le_antisymm le (Nat.le_trans (inc _ _ hi).1 reverse)) (yes a (by omega))
  have reach (i : Nat) (h : i * w ≤ N) : i ≤ r (first N (i * w)) := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih =>
        rw [Nat.succ_mul] at h ⊢
        exact Nat.lt_of_le_of_lt (ih (by omega)) (step _ h)
  exact Nat.lt_of_le_of_lt (reach _ (Nat.div_mul_le_self N w)) (bound _)

/-- The full-binary lower bound is an explicit input. Its output predicate is free.
The additional NOT count comes from sparsity and nested accepted tables. -/
theorem splitCharge {num den w : Nat} (hn : 0 < N) (d : DM raw f b q c)
    (lower : ∀ m, B2 raw f m → num * N ≤ den * m) (s : Sparse f w)
    (yes : ∀ a ≤ N, f (first N a) = true) :
    N / w < 2 ^ q ∧ num * N + den * q ≤ den * (b + q + c) := by
  have live : ∃ g, @raw N g := ⟨_, ⟨0, hn⟩, rfl⟩
  have hb := lower b (absorb d live (fun g h => ⟨g, h, id, fun _ => rfl⟩))
  refine ⟨blocks (rank d) s yes, ?_⟩
  rw [Nat.mul_add, Nat.mul_add]
  omega

#print axioms absorb
#print axioms rank
#print axioms blocks
#print axioms splitCharge
end ChargeSplit
