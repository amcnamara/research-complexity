import Std.Tactic

/- A single cut of the SUM of scores suffices. Prefix p, represented
   in reverse order, fixes blocks to negative words. The unused blocks
   are zero. r is total transcript rank and y is rank plus acceptance
   count, both summed over a common list of draws. -/
namespace PriceCut

variable {X : Type} {f : X → Prop} {r y : List X → Nat}

def Negative (f : X → Prop) (p : List X) : Prop :=
  ∀ a ∈ p, ¬ f a

def Sufficient (f : X → Prop) (r y : List X → Nat) (m good : Nat) : Prop :=
  ∃ p, p.length < m ∧ Negative f p ∧ ∀ x, (f x ↔ r p + good ≤ y (x :: p))

/-- Cost on a failed cut is at least good - bad in rank.
    No distribution on the block words is required. -/
theorem oneCut {m cap good bad : Nat}
    (slack : cap < m * (good - bad))
    (bounded : ∀ p, p.length = m → Negative f p → r p ≤ cap)
    (yes : ∀ p, p.length < m → Negative f p →
      ∀ x, f x → r p + good ≤ y (x :: p))
    (no : ∀ p, p.length < m → Negative f p →
      ∀ x, ¬ f x → y (x :: p) ≤ r (x :: p) + bad) :
    Sufficient f r y m good := by
  apply Classical.byContradiction
  intro fails
  have lt : bad < good := by
    apply Nat.lt_of_not_ge
    intro h
    rw [Nat.sub_eq_zero_of_le h, Nat.mul_zero] at slack
    omega
  have build (i : Nat) (small : i ≤ m) :
      ∃ p, p.length = i ∧ Negative f p ∧ i * (good - bad) ≤ r p := by
    induction i with
    | zero => exact ⟨[], rfl, by simp [Negative], by simp⟩
    | succ i ih =>
      obtain ⟨p, len, neg, paid⟩ := ih (by omega)
      have openSlot : p.length < m := by omega
      have err : ∃ x, ¬ f x ∧ r p + good ≤ y (x :: p) := by
        apply Classical.byContradiction
        intro none
        apply fails
        refine ⟨p, openSlot, neg, fun x => ⟨yes p openSlot neg x, ?_⟩⟩
        intro hit
        exact Classical.byContradiction (fun hx => none ⟨x, hx, hit⟩)
      obtain ⟨x, hx, hit⟩ := err
      have upper := no p openSlot neg x hx
      refine ⟨x :: p, by simp [len], ?_, ?_⟩
      · intro a ha
        rcases List.mem_cons.mp ha with rfl | hp
        · exact hx
        · exact neg a hp
      · rw [Nat.succ_mul]
        omega
  obtain ⟨p, len, neg, paid⟩ := build m (Nat.le_refl _)
  exact Nat.not_le_of_lt slack (Nat.le_trans paid (bounded p len neg))

theorem exactCut (q : Nat)
    (bounded : ∀ p, p.length = q + 1 → Negative f p → r p ≤ q)
    (yes : ∀ p, p.length < q + 1 → Negative f p →
      ∀ x, f x → r p + 1 ≤ y (x :: p))
    (no : ∀ p, p.length < q + 1 → Negative f p →
      ∀ x, ¬ f x → y (x :: p) ≤ r (x :: p)) :
    Sufficient f r y (q + 1) 1 :=
  oneCut (bad := 0) (by simp) bounded yes no

/-- q is the maximum rank of one draw. The sample size is 9(3q+1)u.
    The two counts below sum to that sample size. -/
theorem gap (q u : Nat) (pos : 0 < u) :
    q * (9 * (3*q + 1) * u) <
      (3*q + 1) * ((18*q + 5)*u - (9*q + 4)*u) := by
  rw [← Nat.sub_mul, show 18*q + 5 - (9*q + 4) = 9*q + 1 by omega,
      Nat.add_mul (9*q) 1 u, Nat.one_mul, Nat.mul_add (3*q + 1) (9*q*u) u]
  have eq : q * (9 * (3*q + 1) * u) = (3*q + 1) * (9*q*u) := by ac_rfl
  rw [eq]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos (by omega) pos)

theorem sampleCut (q u : Nat) (pos : 0 < u)
    (bounded : ∀ p, p.length = 3*q + 1 → Negative f p →
      r p ≤ q * (9 * (3*q + 1) * u))
    (yes : ∀ p, p.length < 3*q + 1 → Negative f p →
      ∀ x, f x → r p + (18*q + 5)*u ≤ y (x :: p))
    (no : ∀ p, p.length < 3*q + 1 → Negative f p →
      ∀ x, ¬ f x → y (x :: p) ≤ r (x :: p) + (9*q + 4)*u) :
    Sufficient f r y (3*q + 1) ((18*q + 5)*u) :=
  oneCut (gap q u pos) bounded yes no

end PriceCut

#print axioms PriceCut.oneCut
#print axioms PriceCut.exactCut
#print axioms PriceCut.gap
#print axioms PriceCut.sampleCut
