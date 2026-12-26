module
import all CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching
import all CslibFrontier.Computability.Circuit.Boolean.CliquePacking
import CslibFrontier.Computability.Circuit.Boolean.HalfCliqueNegations
import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import CslibFrontier.Computability.Circuit.Boolean.Substitution
import CslibFrontier.Foundations.Analysis.Convex.StdSimplex
import Mathlib.Tactic.Ring

/-!
An independent selector for the published sparse matching seed.
The irregular sizing of the rows and the input labels are the ones
in the pinned CF certificate. Use the CF conversion to unordered edges.
-/

open Cslib Cslib.BitString.Graph Cslib.Circuits Cslib.Circuits.Boolean
open Cslib.Circuits.Boolean.Signed Fintype Filter Convexity

namespace Tradeoff
noncomputable section

variable {m r s u v k : ℕ}
private abbrev Row (m r : ℕ) := Fin (m / 3) × Fin r × Fin 3
private abbrev Site (m r s u : ℕ) := Row m r ⊕ Fin s ⊕ Fin u
private abbrev Role (m u : ℕ) := Fin (m / 3) ⊕ Unit ⊕ Fin u
private abbrev Block (r s : ℕ) := Fin r × Fin s
local notation "L" x => Sum.inl x
local notation "J" x => Sum.inr (Sum.inl x)
local notation "U" x => Sum.inr (Sum.inr x)

private def role : Site m r s u → Role m u
  | L p => L p.1
  | J _ => J ()
  | U a => U a

private def cert (m : ℕ) := certificate m 1 one_ne_zero

/-- An undirected edge requires both directed tests. -/
private def link (x : Block r s → BitString m) :
    Site m r s u → Site m r s u → Prop
  | L p, L q => p.1 ≠ q.1 ∧ p.2.1 = q.2.1 ∧ (cert m).pair p.1 p.2.2 q.1 q.2.2
  | L p, J j => (cert m).pair p.1 p.2.2 p.1 p.2.2 ∧
    x (p.2.1, j) (bit m p.1 p.2.2) = true
  | J _, J _ => False
  | U i, U j => i ≠ j
  | _, _ => True

private theorem different {x : Block r s → BitString m} {a b : Site m r s u}
    (h : link x a b) : role a ≠ role b := by
  rcases a with a|a|a <;> rcases b with b|b|b <;> simp_all [link, role]

private theorem labels (idx : Block r s ≃ Fin (r * s)) (a b : Site m r s u) :
    ∃ d : (Fin (r*s) × Fin m) ⊕ Bool, ∀ X : Fin (r*s) → BitString m,
      d.elim (fun i => X i.1 i.2) id = true ↔
      link (X ∘ idx) a b ∧ link (X ∘ idx) b a := by
  classical
  have read (p : Row m r) (j : Fin s) :
      ∃ d : (Fin (r*s) × Fin m) ⊕ Bool, ∀ X : Fin (r*s) → BitString m,
        d.elim (fun i => X i.1 i.2) id = true ↔
          (cert m).pair p.1 p.2.2 p.1 p.2.2 ∧ X (idx (p.2.1,j)) (bit m p.1 p.2.2) = true := by
    by_cases h : (cert m).pair p.1 p.2.2 p.1 p.2.2
    · exact ⟨.inl (idx (p.2.1,j), bit m p.1 p.2.2), by simp [h]⟩
    · exact ⟨.inr false, by simp [h]⟩
  rcases a with a|a|a <;> rcases b with b|b|b <;>
    simp only [link, true_and, and_true, Function.comp_apply]
  all_goals first | exact fixed | exact read _ _

private theorem slots (x : Block r s → BitString m)
    (f : Role m u → Site m r s u)
    (adj : ∀ i j, i ≠ j → link x (f i) (f j)) :
    ∃ z : Role m u → Site m r s u,
      (∀ i, role (z i) = i) ∧ ∀ i j, i ≠ j → link x (z i) (z j) := by
  have inj : Function.Injective (role ∘ f) := by
    intro i j eq
    by_contra ne
    exact different (adj i j ne) eq
  let e := Equiv.ofBijective (role ∘ f) (Finite.injective_iff_bijective.mp inj)
  exact ⟨f ∘ e.symm, fun i => e.apply_symm_apply i,
    fun i j ne => adj _ _ (e.symm.injective.ne ne)⟩

private theorem exactOR (hm : 3 ≤ m) (x : Block r s → BitString m) :
    (∃ f : Role m u → Site m r s u, ∀ i j, i ≠ j → link x (f i) (f j)) ↔
      ∃ t, matchingSeed m (x t) = true := by
  constructor
  · rintro ⟨f, hf⟩
    obtain ⟨z,hz,adj⟩ := slots x f hf
    have sel : ∃ j, z (J ()) = J j := by
      have e := hz (J ())
      rcases h : z (J ()) with p|j|a <;> simp [h, role] at e ⊢
    obtain ⟨j, hj⟩ := sel
    have rows (i : Fin (m/3)) : ∃ p : Fin r × Fin 3, z (L i) = L (i, p) := by
      have e := hz (L i)
      rcases h : z (L i) with ⟨i',p⟩|j|a <;> simp [h, role] at e ⊢
      exact e
    choose p hp using rows
    have pair (i l : Fin (m/3)) (ne : i ≠ l) :
        (p i).1 = (p l).1 ∧ (cert m).pair i (p i).2 l (p l).2 := by
      have e := adj (L i) (L l) (by simpa)
      rw [hp, hp] at e
      exact e.2
    have read (i : Fin (m/3)) : (cert m).pair i (p i).2 i (p i).2 ∧
        x ((p i).1,j) (bit m i (p i).2) = true := by
      have e := adj (L i) (J ()) (by simp)
      rw [hp,hj] at e
      exact e
    let a : Fin (m/3) := ⟨0, by omega⟩
    refine ⟨((p a).1,j), ((cert m).accepts_iff _).mpr ⟨fun i => (p i).2, ?_, ?_⟩⟩
    · intro i l
      by_cases e : i = l
      · subst l
        exact (read i).1
      · exact (pair i l e).2
    · intro i w hw
      change w = bit m i (p i).2 at hw
      have eq : (p a).1 = (p i).1 := by
        by_cases e : a = i
        · rw [e]
        · exact (pair a i e).1
      rw [eq,hw]
      exact (read i).2
  · rintro ⟨⟨a,j⟩,ht⟩
    obtain ⟨w,valid,used⟩ := ((cert m).accepts_iff _).mp ht
    let f : Role m u → Site m r s u
      | L i => L (i,a,w i)
      | J _ => J j
      | U t => U t
    refine ⟨f, ?_⟩
    rintro (i|i|i) (l|l|l) ne <;> simp [f, link] at ne ⊢
    · exact ⟨ne,valid i l⟩
    · exact ⟨valid i i,used i _ rfl⟩
    · exact ne

/-- Complete restriction, including the unordered edge indexing. -/
theorem packs (hm : 3 ≤ m) (hs : 0 < s) (height : m / 3 + 1 ≤ k)
    (space : m / 3 * (r * 3) + s + (k - (m/3 + 1)) ≤ v) :
    Packs (clique v k) (r * s) (matchingSeed m) := by
  let u := k - (m/3 + 1)
  let _ : Nonempty (Site m r s u) := ⟨J ⟨0,hs⟩⟩
  let idx : Block r s ≃ Fin (r*s) := Fintype.equivOfCardEq (by simp [Block])
  have room : card (Site m r s u) ≤ v := by
    simp only [Site, Row, card_sum, card_prod, card_fin, u]
    omega
  have total : card (Role m u) = k := by
    simp only [Role,card_sum,card_unit,card_fin,u]
    omega
  refine clique_slots room total (fun X => link (X ∘ idx))
    (fun _ _ h => different h rfl) (labels idx) _ ?_
  intro X
  rw [exactOR hm]
  constructor
  · rintro ⟨i,hi⟩
    exact ⟨idx i,hi⟩
  · rintro ⟨i,hi⟩
    obtain ⟨j,rfl⟩ := idx.surjective i
    exact ⟨j,hi⟩

#print axioms packs


private def up (v d : ℕ) := (v + d - 1) / d

private theorem rounding {d : ℕ} (hd : 0 < d) :
    v ≤ d * up v d ∧ d * up v d < v + d := by
  have lo := Nat.lt_div_mul_add (a := v + d - 1) hd
  have hi := Nat.div_mul_le_self (v+d-1) d
  unfold up
  rw [Nat.mul_comm]
  omega

/-- Every allowed seed length, both half roundings. -/
theorem capacity (hm : 3 ≤ m) (fits : 8*m ≤ v)
    (hk : k = v/2 ∨ k = (v+1)/2) :
    ∃ b, edgeCount v ≤ 32 * m * b ∧ Packs (clique v k) b (matchingSeed m) := by
  let r := up v (8*m)
  let s := up v 8
  have ⟨rlo,rhi⟩ := rounding (v := v) (show 0 < 8*m by omega)
  have ⟨slo,shi⟩ := rounding (v := v) (show 0 < 8 by decide)
  change v ≤ 8*m*r at rlo
  change 8*m*r < v + 8*m at rhi
  change v ≤ 8*s at slo
  change 8*s < v + 8 at shi
  refine ⟨r*s, ?_, packs hm (by omega : 0 < s) (by omega) ?_⟩
  · have twice : 2 * edgeCount v ≤ 2 * (32 * m * (r*s)) := calc
      2 * edgeCount v = v * (v-1) := by
        rw [edgeCount_eq_choose,Nat.choose_two_right]
        have := Nat.even_mul_pred_self v
        exact Nat.mul_div_cancel' this.two_dvd
      _ ≤ v*v := Nat.mul_le_mul_left _ (Nat.sub_le _ _)
      _ ≤ 8*m*r * (8*s) := Nat.mul_le_mul rlo slo
      _ = 2 * (32 * m * (r*s)) := by ring
    omega
  · have count : m / 3 * (r * 3) ≤ m*r := calc
      m / 3 * (r * 3) = m / 3 * 3 * r := by ring
      _ ≤ m*r := Nat.mul_le_mul_right _ (Nat.div_mul_le_self _ _)
    rw [Nat.mul_assoc] at rhi
    omega

theorem compose {N n b : ℕ} {F : BooleanFunction n} {G : BooleanFunction N}
    {g : BooleanFunction m} (wiring : Fin n → Fin N ⊕ Bool)
    (projects : ∀ y, F (substitute wiring y) = G y) (packed : Packs G b g) :
    Packs F b g := by
  obtain ⟨ρ,h⟩ := packed
  refine ⟨fun i => (wiring i).elim ρ Sum.inr, fun X => ?_⟩
  let y : BitString N := fun i => (ρ i).elim (fun j => X j.1 j.2) id
  have eq : (fun i => ((wiring i).elim ρ Sum.inr).elim (fun j => X j.1 j.2) id) =
      substitute wiring y := by
    funext i
    unfold substitute
    cases wiring i <;> rfl
  rw [eq, projects]
  exact h X

/-- Actual CF seed and finite vote theorem. For the composed projection
the sample count depends on n, the ambient size, while b depends on v. -/
theorem vote :
    ∃ c : ℕ, 0 < c ∧ ∀ᶠ m : ℕ in atTop,
    ∀ (v k q n s : ℕ), 8*m ≤ v → (k = v/2 ∨ k = (v+1)/2) →
      192*m*2^q ≤ edgeCount v → ∀ (F : BooleanFunction n)
      (wiring : Fin n → Fin (edgeCount v) ⊕ Bool),
      (∀ y, F (substitute wiring y) = clique v k y) →
      ∀ {ι : Type} [Fintype ι] (p : StdSimplex ℝ ι) (C : ι → Circuit signature n 1),
      (∀ i, (C i).size ≤ s) → (∀ i, (C i).program.cost notCost ≤ q) →
      (∀ x, (2 : ℝ)/3 ≤ ∑ i, p.weights i *
        ((decide ((C i).eval interpretation x 0 = F x)).toNat : ℝ)) →
      2^(m/c) < voteCost n s q := by
  obtain ⟨c, hc, hard⟩ := matchingSeed_hard
  refine ⟨c, hc, ?_⟩
  filter_upwards [hard, eventually_ge_atTop 3] with m lower hm
  intro v k q n s fits half number F wire projects ι _ p C size neg good
  obtain ⟨b, enough, packed⟩ := capacity hm fits half
  have zero : matchingSeed m 0 = false := by
    by_contra! h
    have yes : matchingSeed m 0 = true := by simpa using h
    have one : matchingSeed m = fun _ => true := funext fun x =>
      Bool.eq_true_of_true_le (yes ▸ (cert m).monotone fun _ => Bool.false_le _)
    apply lower
    rw [one]
    exact (IsTest.const true).mono (Nat.two_pow_pos _)
  by_contra! cheap
  have upper := not_bound_of_packed (compose wire projects packed) zero
    (fun h => lower (h.mono cheap)) p C size neg good
  have strict : b < 6*2^q := by
    have := Nat.two_pow_pos q
    omega
  have contradiction : edgeCount v < 192*m*2^q := calc
    edgeCount v ≤ 32*m*b := enough
    _ < 32*m*(6*2^q) := Nat.mul_lt_mul_of_pos_left strict (by omega)
    _ = 192*m*2^q := by ring
  exact (not_lt_of_ge number) contradiction

#print axioms capacity
#print axioms compose
#print axioms vote


end
end Tradeoff
