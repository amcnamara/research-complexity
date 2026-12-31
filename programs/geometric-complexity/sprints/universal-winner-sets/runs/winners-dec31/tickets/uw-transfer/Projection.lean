import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Topology.Baire.CompleteMetrizable
import Mathlib.Topology.Baire.Lemmas
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Max

/- Dense prefix test and length bookkeeping for TRANSFER §4.
   A price v evaluates prefix i by s i v. All completions have that score.
   R, C, Q denote scalar supports already pulled back to prefix price space. -/

namespace WinnerProjection

variable {E I : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [CompleteSpace E] [Fintype I] [Nonempty I]

omit [CompleteSpace E] in
lemma denseNe (f g : E →L[ℝ] ℝ) (hne : f ≠ g) :
    Dense {v | f v ≠ g v} := by
  let L := f.toLinearMap - g.toLinearMap
  have hker : LinearMap.ker L ≠ ⊤ := by
    intro h
    apply hne
    ext v
    exact sub_eq_zero.mp (LinearMap.congr_fun (LinearMap.ker_eq_top.mp h) v)
  have he : {v | f v ≠ g v} = (LinearMap.ker L : Set E)ᶜ := by
    ext v
    simp [L, sub_eq_zero]
  rw [he, ← interior_eq_empty_iff_dense_compl, ← Set.not_nonempty_iff_eq_empty]
  exact fun h => hker ((LinearMap.ker L).eq_top_of_nonempty_interior' h)

open scoped Classical

/-- The winners among all prefix and suffix pairs, with k possible suffixes. -/
def topWords (s : I → E →L[ℝ] ℝ) (k : ℕ) (v : E) (x : I × Fin k) : Prop :=
  ∀ j, s j v ≤ s x.1 v

theorem denseCount (s : I → E →L[ℝ] ℝ) (hs : Function.Injective s) (k : ℕ) :
    Dense {v | Fintype.card {x // topWords s k v x} = k} := by
  let U (p : {p : I × I // p.1 ≠ p.2}) := {v | s p.val.1 v ≠ s p.val.2 v}
  have hd : Dense (⋂ p, U p) :=
    dense_iInter_of_isOpen (fun p => isOpen_ne_fun (s p.val.1).continuous (s p.val.2).continuous)
      (fun p => denseNe _ _ (hs.ne p.property))
  apply hd.mono
  intro v hv
  obtain ⟨i, _, hi⟩ := Finset.univ.exists_max_image (fun j => s j v) Finset.univ_nonempty
  have first (x : I × Fin k) (hx : topWords s k v x) : x.1 = i := by
    by_contra h
    exact (Set.mem_iInter.mp hv ⟨(x.1, i), h⟩) (le_antisymm (hi _ (Finset.mem_univ _)) (hx i))
  let e : {x // topWords s k v x} ≃ Fin k :=
    { toFun := fun x => x.val.2
      invFun := fun j => ⟨(i, j), fun l => hi l (Finset.mem_univ _)⟩
      left_inv := fun x => Subtype.ext (Prod.ext (first _ x.property).symm rfl)
      right_inv := fun _ => rfl }
  exact (Fintype.card_congr e).trans (Fintype.card_fin k)

theorem projectSupports (s : I → E →L[ℝ] ℝ) (hs : Function.Injective s) (k : ℕ)
    (R C Q : E → ℝ) (hR : Continuous R) (hC : Continuous C) (hQ : Continuous Q)
    (eligible : ∀ v, Fintype.card {x // topWords s k v x} = k → R v = C v + Q v) :
    ∀ v, R v = C v + Q v := by
  have h : Set.EqOn R (fun v => C v + Q v)
      {v | Fintype.card {x // topWords s k v x} = k} := fun v hv => eligible v hv
  exact fun v => h.closure hR (hC.add hQ) (denseCount s hs k v)

def retained (n : ℕ) := n - n.log2

lemma reaches (d : ℕ) (hd : 1 ≤ d) : d ≤ retained (2*d) := by
  have h : (2*d).log2 < d+1 := by
    apply (Nat.log2_lt (by omega)).mpr
    rw [pow_succ]
    have := Nat.lt_two_pow_self (n := d)
    omega
  unfold retained
  omega

lemma noSkip (n : ℕ) (hn : 2 ≤ n) : retained (n+1) ≤ retained n + 1 := by
  have h : n.log2 ≤ (n+1).log2 :=
    (Nat.le_log2 (by omega)).mpr ((Nat.log2_self_le (by omega)).trans (Nat.le_succ n))
  unfold retained
  omega

theorem everyLength (d : ℕ) (hd : 1 ≤ d) :
    ∃ n, 2 ≤ n ∧ n ≤ 2*d ∧ retained n = d := by
  suffices ∀ t, 2 ≤ t → d ≤ retained t → ∃ n, 2 ≤ n ∧ n ≤ t ∧ retained n = d from
    this (2*d) (by omega) (reaches d hd)
  intro t
  induction t with
  | zero => omega
  | succ t ih =>
    intro ht h
    by_cases he : retained (t+1) = d
    · exact ⟨t+1, ht, le_rfl, he⟩
    have htwo : 2 ≤ t := by
      by_contra hlt
      have : t = 1 := by omega
      subst t
      have : retained (1+1) = 1 := by
        unfold retained
        rw [show 1+1 = 2^1 by decide, Nat.log2_two_pow, pow_one]
      omega
    have := noSkip t htwo
    obtain ⟨n, hn, hnt, hn'⟩ := ih htwo (by omega)
    exact ⟨n, hn, by omega, hn'⟩

/-- A nondecreasing all-length upper envelope on the restricted costs also
    bounds the original costs. No monotonicity of the costs is required. -/
theorem envelope (V W P : ℕ → ℕ) (step : ∀ n, 2 ≤ n → V (retained n) ≤ W n)
    (bound : ∀ n, 2 ≤ n → W n ≤ P n) (mono : Monotone P)
    (d : ℕ) (hd : 1 ≤ d) : V d ≤ P (2*d) := by
  obtain ⟨n, hn, hn', he⟩ := everyLength d hd
  have hv := step n hn
  rw [he] at hv
  exact hv.trans ((bound n hn).trans (mono hn'))

#print axioms projectSupports
#print axioms everyLength
#print axioms envelope

end WinnerProjection
