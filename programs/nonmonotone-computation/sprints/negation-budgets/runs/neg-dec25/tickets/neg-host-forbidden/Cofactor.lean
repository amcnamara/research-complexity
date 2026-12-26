import CslibFrontier.Computability.Circuit.Boolean.MonotoneTest
import CslibFrontier.Computability.Circuit.Simulation

/-! Monotone Shannon expansion in the zero-NOT test model.
Fixed positions remain as dummy inputs. -/

namespace Cslib.Circuits.Boolean.Avoid
variable {e r s v : ℕ}

private theorem combine {f g : BitString e → Bool} (hf : IsTest r f) (hg : IsTest s g)
    (conj : Bool) :
    IsTest (r+s+1) (fun x => if conj then f x && g x else f x || g x) := by
  obtain ⟨c, hc, zc, ec⟩ := hf
  obtain ⟨d, hd, zd, ed⟩ := hg
  let out : Circuit signature 2 1 := if conj then Circuit.oneGate .and id else Circuit.oneGate .or id
  let pair := Circuit.pi ![c,d]
  have o : out.size = 1 := by cases conj <;> rfl
  have z : out.program.cost notCost = 0 := by cases conj <;> rfl
  refine ⟨out.comp pair, ?_, ?_, fun x => ?_⟩
  · rw [Circuit.size_comp, o]
    simp [pair, Fin.sum_univ_two]
    omega
  · rw [Circuit.cost_program_comp, z, Circuit.cost_program_pi, Fin.sum_univ_two]
    simp [zc, zd]
  · rw [Circuit.eval_comp]
    dsimp only
    rw [← ec, ← ed]
    have p (j) : pair.eval interpretation x j = (![c,d] j).eval interpretation x 0 :=
      by simp only [pair, Circuit.eval_pi]
    cases conj
    · change (pair.eval interpretation x 0 || pair.eval interpretation x 1) = _
      rw [p, p]
      rfl
    · change (pair.eval interpretation x 0 && pair.eval interpretation x 1) = _
      rw [p, p]
      rfl

private theorem join {g : BitString e → Bool} (hg : Monotone g) (i : Fin e)
    (lo : IsTest r fun y => g (Function.update y i false))
    (hi : IsTest s fun y => g (Function.update y i true)) :
    IsTest (r+s+2) g := by
  have lit : IsTest 0 (fun y : BitString e => y i) :=
    ⟨Circuit.wiring signature (fun _ => i), le_rfl, rfl, fun _ => rfl⟩
  have both := combine lo (combine hi lit true) false
  have iden : (fun y => g (Function.update y i false) ||
      (g (Function.update y i true) && y i)) = g := by
    funext y
    have atSelf : Function.update y i (y i) = y := Function.update_eq_self i y
    have below : Function.update y i false ≤ y := by
      intro j
      by_cases h : j = i <;> simp [h]
    cases h : y i
    · rw [h] at atSelf
      simp [atSelf]
    · rw [h] at atSelf
      rw [atSelf]
      have hle := Bool.le_iff_imp.mp (hg below)
      cases h1 : g y <;> cases h2 : g (Function.update y i false) <;> simp_all
  rw [← iden]
  exact both.mono (by omega)

def patch (S : Finset (Fin e)) (a y : BitString e) : BitString e :=
  fun i => if i ∈ S then a i else y i

theorem patch_mono (S : Finset (Fin e)) (a : BitString e) : Monotone (patch S a) := by
  intro x y h i
  unfold patch
  split
  · exact le_rfl
  · exact h i

/-- An exact test for every cofactor gives an exact monotone test on the cube. -/
theorem expand (S : Finset (Fin e)) (g : BitString e → Bool) (hg : Monotone g)
    (leaves : ∀ a, IsTest r (fun y => g (patch S a y))) :
    ∃ k, IsTest k g ∧ k + 2 ≤ 2 ^ S.card * (r + 2) := by
  induction S using Finset.induction_on generalizing g with
  | empty =>
    have h : (fun y => g (patch ∅ (fun _ => true) y)) = g := by
      funext y
      exact congrArg g (funext fun j => by simp [patch])
    exact ⟨r, h ▸ leaves (fun _ => true), by simp⟩
  | @insert i S fresh ih =>
    have branch (u : Bool) : ∃ k, IsTest k (fun y => g (Function.update y i u)) ∧
        k+2 ≤ 2 ^ S.card * (r+2) := by
      apply ih
      · intro x y h
        apply hg
        intro j
        by_cases he : j = i
        · simp [he]
        · simpa [he] using h j
      · intro a
        have eq (y) : Function.update (patch S a y) i u =
            patch (insert i S) (Function.update a i u) y := by
          funext j
          by_cases he : j = i <;> simp [patch, he]
        simp only [eq]
        exact leaves _
    obtain ⟨r₀, lo, l⟩ := branch false
    obtain ⟨r₁, hi, h⟩ := branch true
    refine ⟨_, join hg i lo hi, ?_⟩
    rw [Finset.card_insert_of_notMem fresh, pow_succ', Nat.mul_assoc]
    omega

/-- The Hamming size of the forbidden set, not its location, prices the loss. -/
theorem avoid (S : Finset (Fin e)) (few : S.card ≤ v)
    (g : BitString e → Bool) (hg : Monotone g)
    (hard : ∀ k, IsTest k g → 2 ^ (2*v) < e + k + 2)
    (price : e+r+2 ≤ 2 ^ v) (pos : 1 ≤ r) :
    ∃ a, g (patch S a (fun _ => true)) = true ∧ ¬ IsTest r (fun y => g (patch S a y)) := by
  classical
  have someHard : ∃ a, ¬ IsTest r (fun y => g (patch S a y)) := by
    by_contra! allSmall
    obtain ⟨k, test, h⟩ := expand S g hg allSmall
    have h' := Nat.mul_le_mul_right (r+2) (Nat.pow_le_pow_right (show 0 < 2 by decide) few)
    have hn := Nat.mul_le_mul_left (2^v) price
    have he := Nat.mul_le_mul_right e (show 1 ≤ 2^v by omega)
    rw [← pow_add, Nat.mul_add, Nat.mul_add] at hn
    rw [Nat.mul_add (2^v)] at h'
    have lb := hard k test
    rw [two_mul] at lb
    omega
  obtain ⟨a, high⟩ := someHard
  refine ⟨a, ?_, high⟩
  apply Bool.eq_true_of_not_eq_false
  intro no
  apply high
  have zero : (fun y => g (patch S a y)) = fun _ => false := by
    funext y
    have h := hg (patch_mono S a (show y ≤ (fun _ => true) from fun _ => Bool.le_true _))
    rw [no] at h
    exact le_antisymm h (Bool.false_le _)
  rw [zero]
  exact (IsTest.const false).mono pos

#print axioms avoid
end Cslib.Circuits.Boolean.Avoid
