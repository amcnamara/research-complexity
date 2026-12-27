import Mathlib.Data.Sym.Card
import Mathlib.Data.Fin.Tuple.Sort
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators

/-! A freely paired set of stubs. On an admissible pair, the arrangement
of the right colors on the left determines the right vertex labels. -/

namespace DenseHistogram

open Fintype
variable {C V W : Type*} [LinearOrder C] [Fintype C] [Fintype W] {n : ℕ}

private def hist (f : Fin n → C) : Sym C n :=
  ⟨List.ofFn f, by simp⟩

omit [Fintype C] in
private theorem sorted {f g : Fin n → C} (h : hist f = hist g) :
    f ∘ Tuple.sort f = g ∘ Tuple.sort g := by
  have hp : (List.ofFn f).Perm (List.ofFn g) :=
    Multiset.coe_eq_coe.mp (congrArg (fun s : Sym C n => s.val) h)
  exact List.ofFn_injective <| List.eq_of_perm_of_sorted
    (((Tuple.sort f).ofFn_comp_perm f).trans (hp.trans ((Tuple.sort g).ofFn_comp_perm g).symm))
    (Tuple.monotone_sort f).ofFn_sorted (Tuple.monotone_sort g).ofFn_sorted

/-- W indexes valid pairs of permutations and assignments. The bound
does not require the recovery rule or the color map to be linear. -/
theorem count (π : W → Equiv.Perm (Fin n)) (x : W → V)
    (onRight : V → Fin n → C) (recover : (Fin n → C) → V)
    (valid : ∀ w, recover (onRight (x w) ∘ π w) = x w)
    (uniq : ∀ u v, π u = π v → x u = x v → u = v) :
    card W ≤ (card C + n - 1).choose n * card (Equiv.Perm (Fin n)) := by
  classical
  let f := onRight ∘ x
  let encode : W → Sym C n × Equiv.Perm (Fin n) := fun w =>
    (hist (f w), (π w).trans (Tuple.sort (f w)).symm)
  have inj : Function.Injective encode := by
    intro u v h
    have hs : hist (f u) = hist (f v) := congrArg Prod.fst h
    have he : (π u).trans (Tuple.sort (f u)).symm =
        (π v).trans (Tuple.sort (f v)).symm := congrArg Prod.snd h
    have same : f u ∘ π u = f v ∘ π v := by
      have eq := congrArg₂ (fun (g : Fin n → C) (a : Equiv.Perm (Fin n)) => g ∘ a)
        (sorted hs) he
      funext i
      simpa [Function.comp] using congrFun eq i
    have hx : x u = x v := (valid u).symm.trans ((congrArg recover same).trans (valid v))
    refine uniq u v ?_ hx
    have hf : f u = f v := congrArg onRight hx
    rw [hf] at he
    exact Equiv.ext fun i => (Tuple.sort (f v)).symm.injective (DFunLike.congr_fun he i)
  have le := card_le_of_injective encode inj
  rwa [card_prod, Sym.card_sym_eq_choose] at le

/-- The sum over every pairing is bounded by the histogram count
times the number of pairings. -/
theorem total [Fintype V] [DecidableEq V]
    (onRight : V → Fin n → C) (recover : (Fin n → C) → V) :
    ∑ π : Equiv.Perm (Fin n), card {v : V // recover (onRight v ∘ π) = v} ≤
      (card C + n - 1).choose n * card (Equiv.Perm (Fin n)) := by
  let W := Σ π : Equiv.Perm (Fin n), {v : V // recover (onRight v ∘ π) = v}
  rw [← card_sigma]
  refine count (fun w : W => w.1) (fun w => w.2.val) onRight recover
    (fun w => w.2.property) ?_
  rintro ⟨p, x⟩ ⟨q, y⟩ (h : p = q) (e : x.val = y.val)
  subst q
  rw [Subtype.ext e]

#print axioms count
#print axioms total

end DenseHistogram
