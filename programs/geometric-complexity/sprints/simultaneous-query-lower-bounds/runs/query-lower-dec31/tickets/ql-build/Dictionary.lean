import Characters
import Tags
import Density
import Recovery
import Mathlib.Tactic.FinCases

/- Integrate the real common-row identity, the binary tag and one address per
   translation. All data are indexed by the full group, with arbitrary zeros
   on the columns to be dropped before applying the square minor. -/
namespace SignedDictionary
open Finset QuadraticTag SignLayers ShiftCharacters SignDensity
open scoped symmDiff
noncomputable section

def pm (x : F) : ℝ := if x = 0 then 1 else -1
theorem pm_add (x y : F) : pm (x+y) = pm x * pm y := by
  fin_cases x <;> fin_cases y <;> norm_num [pm, F]
  decide
theorem pm_sum {I : Type} (s : Finset I) (x : I → F) :
    pm (∑ i ∈ s, x i) = ∏ i ∈ s, pm (x i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [pm]
  | @insert i s h ih => rw [sum_insert h, prod_insert h, pm_add, ih]

variable {P C : Type} [Fintype P] [DecidableEq P] [Fintype C] [LinearOrder C]

def pair (w : Row P C) (h : G P C) : F :=
  (∑ p, ∑ k ∈ w.1 p, h.1 p k) + (∑ p, ∑ k ∈ w.2 p, h.2 p k)
def walsh (w : Row P C) (h : G P C) := pm (pair w h)

omit [DecidableEq P] [Fintype C] [LinearOrder C] in
theorem translate (w : Row P C) (h t : G P C) :
    walsh w h = walsh w (h+t) * walsh w t := by
  have hpair : pair w (h+t) = pair w h + pair w t := by
    simp only [pair, Prod.fst_add, Prod.snd_add, Pi.add_apply, sum_add_distrib]
    abel
  have zero : pair w t + pair w t = 0 := by
    nth_rw 1 [← ZMod.neg_eq_self_mod_two (pair w t)]
    exact neg_add_cancel _
  rw [walsh, walsh, walsh, ← pm_add, hpair, add_assoc, zero, add_zero]

omit [Fintype C] in
theorem inner (w : P → Finset C) (p : P) (a : Finset C) :
    (∑ q, ∑ k ∈ w q, (if q = p then vec a else (0 : C → F)) k) =
      ∑ k ∈ a, vec (w p) k := by
  rw [sum_eq_single p]
  · simp only [if_true, vec]
    rw [← sum_filter, ← sum_filter]
    simp [filter_mem_eq_inter, inter_comm]
  · intro q _ h
    simp [h]
  · simp

omit [Fintype C] in
theorem shifted (w : Row P C) (i : P × P) (a : Finset C) :
    walsh w (shift i.1 i.2 a) = ∏ k ∈ a, bit (val w i) k := by
  unfold walsh pair shift
  dsimp only
  rw [inner, inner, ← sum_add_distrib, pm_sum]
  apply prod_congr rfl
  intro k _
  rw [pm_add]
  by_cases h : k ∈ w.1 i.1 <;> by_cases g : k ∈ w.2 i.2 <;>
    simp [bit, SignDensity.val, vec, mem_symmDiff, h, g, pm, F]

abbrev Labels (C : Type) [Fintype C] [LinearOrder C] (r : ℕ) :=
  Σ i : Fin r, ↥(powersetCard (2 * node i) (univ : Finset C))

variable {r : ℕ}
def tr (i : P × P) (a : Labels C r) := shift i.1 i.2 a.2.val
def perm (i : P × P) (a : Labels C r) := Equiv.addRight (tr i a)

theorem simultaneous (hs : Fintype.card C = 4*r) (w : Row P C) (hw : good r w) (i : P × P) :
    (∑ a : Labels C r, weight a.1 * walsh w (tr i a)) = 1 := by
  have e := commonSphere hs (val w i) (hw i).1 (hw i).2
  rw [Fintype.sum_sigma]
  apply Eq.trans _ e
  apply sum_congr rfl
  intro b _
  rw [sphere, mul_sum]
  conv_rhs => rw [← Finset.sum_attach]
  simp only [tr, shifted]
  rfl

def left (p : P) (k : C) : G P C := (fun i => if i = p then vec {k} else 0, 0)
def right (q : P) (k : C) : G P C := (0, fun j => if j = q then vec {k} else 0)

omit [Fintype C] [Fintype P] in
theorem unzip (p q : P) (a : Finset C) :
    shift p q a = ∑ k ∈ a, (left p k + right q k) := by
  apply Prod.ext
  · funext i j
    simp only [shift, Prod.fst_sum, Finset.sum_apply, Prod.fst_add, left, right, add_zero]
    by_cases h : i = p <;> simp [h, vec, eq_comm]
  · funext i j
    simp only [shift, Prod.snd_sum, Finset.sum_apply, Prod.snd_add, left, right, zero_add]
    by_cases h : i = q <;> simp [h, vec, eq_comm]

def addr (z : P × P → F) (h : G P C) : G P C :=
  (fun p k => dot z (cross h (left p k)), fun q k => dot z (cross h (right q k)))

def mask (y : G P C) (i : P × P) (a : Labels C r) :=
  pm (∑ k ∈ a.2.val, (y.1 i.1 k + y.2 i.2 k))

theorem reads (z : P × P → F) (h : G P C) (i : P × P) (a : Labels C r) :
    pm (dot z (S h)) * mask (addr z h) i a = pm (dot z (S (h + tr i a))) * pm (z i) := by
  let f : G P C →+ F := {
    toFun := fun t => dot z (cross h t)
    map_zero' := by simp [dot, cross, B]
    map_add' := address z h }
  have form : mask (addr z h) i a = pm (dot z (cross h (tr i a))) := by
    change _ = pm (f (tr i a))
    rw [tr, unzip, map_sum]
    simp only [map_add, mask, addr]
    rfl
  have sz : a.2.val.card = 4 * a.1.val + 2 := by
    rw [(mem_powersetCard.mp a.2.property).2, node]
    ring
  rw [form, ← pm_add, ← pm_add, tr, cancel _ _ _ _ _ _ sz]

theorem dictionary (hs : Fintype.card C = 4*r) (z : P × P → F)
    (W : P × P → G P C → ℝ) (w : Row P C) (hw : good r w) :
    (∑ h, walsh w h * (pm (dot z (S h)) *
        SignRecovery.table (perm (P := P) (C := C) (r := r)) (fun a => weight a.1)
          mask W h (addr z h))) =
      ∑ s, walsh w s * (pm (dot z (S s)) * ∑ i, pm (z i) * W i s) := by
  exact SignRecovery.project perm (fun a => weight a.1) mask W (addr z)
    (fun i => pm (z i)) (fun h => pm (dot z (S h))) (walsh w)
    (fun i a => walsh w (tr i a)) (fun h i a => reads z h i a)
    (fun h i a => translate w h (tr i a)) (simultaneous hs w hw)

#print axioms simultaneous
#print axioms reads
#print axioms dictionary
end
end SignedDictionary
