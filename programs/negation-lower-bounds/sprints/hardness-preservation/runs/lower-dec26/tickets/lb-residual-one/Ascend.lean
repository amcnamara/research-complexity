import Std.Tactic

/- A possible installation u is chosen before the residual input x is supplied.
   A move pins a losing x. No computability of the choice is needed. -/
namespace Ascend

theorem select {X U : Type} (cap : Nat) (win : X → Prop) (allowed : Nat → U → Prop)
    (rank : U → X → Nat)
    (start : ∃ u, allowed 0 u)
    (bounded : ∀ i u, allowed i u → ∀ x, rank u x ≤ cap)
    (move : ∀ i u, i < cap → allowed i u → ∀ x, ¬win x →
        ∃ v, allowed (i + 1) v ∧ ∀ y, rank u x ≤ rank v y) :
    ∃ i u, i ≤ cap ∧ allowed i u ∧ (∀ y, i ≤ rank u y) ∧
      (∀ x, ¬win x → rank u x ≤ i) := by
  classical
  apply Classical.byContradiction
  intro bad
  have reach : ∀ i, i ≤ cap → ∃ u, allowed i u ∧ ∀ y, i ≤ rank u y := by
    intro i
    induction i with
    | zero =>
      intro _
      obtain ⟨u, hu⟩ := start
      exact ⟨u, hu, fun _ => Nat.zero_le _⟩
    | succ i ih =>
      intro h
      obtain ⟨u, hu, lo⟩ := ih (by omega)
      have over : ¬∀ x, ¬win x → rank u x ≤ i :=
        fun h' => bad ⟨i, u, by omega, hu, lo, h'⟩
      obtain ⟨x, badx⟩ := Classical.not_forall.mp over
      have hx : ¬win x := fun hw => badx (fun hn => False.elim (hn hw))
      have high : ¬rank u x ≤ i := fun h0 => badx (fun _ => h0)
      obtain ⟨v, hv, next⟩ := move i u (by omega) hu x hx
      exact ⟨v, hv, fun y => Nat.le_trans (Nat.lt_of_not_le high) (next y)⟩
  obtain ⟨u, hu, lo⟩ := reach cap (Nat.le_refl _)
  exact bad ⟨cap, u, Nat.le_refl _, hu, lo, fun x _ => bounded _ _ hu x⟩

def code (a : Bool) (b : Bool → Bool) := 2 * a.toNat + (b (!a)).toNat

/-- A fixed proposal, using the prefix gates already evaluated at that proposal. -/
def once (i : Nat) (a : Bool) (b : Bool → Bool) (tail : Bool → Bool → Bool) :=
  let z := decide (i < 2)
  let w := decide (i % 2 = 0)
  (a && z) || (b z && w) || tail z w

theorem recover (i : Nat) (hi : i ≤ 3) (a : Bool) (b : Bool → Bool)
    (tail : Bool → Bool → Bool) (target : Bool)
    (ok : tail (!a) (!(b (!a))) = target)
    (lo : i ≤ code a b) (neg : target = false → code a b ≤ i) :
    once i a b tail = target := by
  have casesI : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by omega
  rcases casesI with rfl | rfl | rfl | rfl <;>
    cases a <;> cases target <;> cases h : b true <;> cases g : b false <;>
    simp_all [once, code]

/-- Gain on a single aggregate when converting a cohort to all ones. -/
theorem gains (D l f B lost rest previous next : Nat)
    (live : f + l = D) (cohort : 2 * B + l = 2 * D) (loss : 2 * lost ≤ l)
    (top : previous ≤ rest + lost + f) (bot : rest + B ≤ next) :
    previous ≤ next := by omega

/-- For a prefix of two NOTs an upgrade in each transition fits, with exceptions. -/
theorem room (D l B E : Nat) (large : 2 ≤ l) (exc : 2 * E ≤ l)
    (cohort : 2 * B + l = 2 * D) : 3 * B + E + 2 ≤ 3 * D := by omega

#print axioms select
#print axioms recover
#print axioms gains
#print axioms room

end Ascend
