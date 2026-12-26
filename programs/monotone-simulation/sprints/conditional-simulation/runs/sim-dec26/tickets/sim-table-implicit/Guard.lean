import Std.Tactic

/- A rank trace records exactly the two inequalities from the edge rows:
   projection onto the deleted vertex and the successive minimum-degree bound.
   The geometric proof of these premises is in guard.md. -/
namespace CountGuard

def pairs : Nat → Nat
  | 0 => 0
  | n+1 => pairs n + n

theorem pairs_mono {u v : Nat} (h : u ≤ v) : pairs u ≤ pairs v := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => rw [pairs]; omega

def ell (d b r : Nat) := (r-b)/d

theorem ell_mono {d : Nat} (b : Nat) (hd : 0 < d) {r R : Nat} (h : r ≤ R) :
    ell d b r ≤ ell d b R := by
  apply (Nat.le_div_iff_mul_le hd).mpr
  exact Nat.le_trans (Nat.div_mul_le_self _ _) (Nat.sub_le_sub_right h b)

inductive Trace (d b : Nat) : Nat → Nat → Prop
  | empty : Trace d b 0 0
  | step {a r g R : Nat} : Trace d b a r → r + min g d ≤ R →
      (d ≤ g → b + (g-d+1)*d ≤ R) → Trace d b (a+g) R

theorem excess {a R d b : Nat} (hd : 0 < d) (t : Trace d b a R) :
    a ≤ R + pairs (ell d b R) := by
  induction t with
  | empty => exact Nat.zero_le _
  | @step a r g R _ drop block ih =>
    by_cases ge : d ≤ g
    · have rank := block ge
      have gBound : g-d+1 ≤ ell d b R := (Nat.le_div_iff_mul_le hd).mpr (by omega)
      have more : ell d b r + 1 ≤ ell d b R := by
        apply (Nat.le_div_iff_mul_le hd).mpr
        rw [Nat.add_mul, Nat.one_mul]
        have basic : ell d b r * d ≤ r-b := Nat.div_mul_le_self _ _
        rw [Nat.add_mul, Nat.one_mul] at rank
        omega
      have n : 0 < ell d b R := by omega
      have prev := pairs_mono (show ell d b r ≤ ell d b R - 1 by omega)
      have step : pairs (ell d b R) = pairs (ell d b R - 1) + (ell d b R - 1) := by
        cases e : ell d b R with
        | zero => omega
        | succ _ => rfl
      omega
    · have weak := pairs_mono (ell_mono b hd (show r ≤ R by omega))
      omega

theorem completions {a R d b e : Nat} (hd : 0 < d)
    (t : Trace d b (e+a) R) (span : R ≤ e) :
    a ≤ pairs (ell d b e) := by
  have upper := excess hd t
  have mono := pairs_mono (ell_mono b hd span)
  omega

theorem safe {m n w d b e c : Nat} (hd : 0 < d)
    (cutoff : m < n-(w-1)-pairs (ell d b (w-1)))
    (low : e < w) (limit : c ≤ pairs (ell d b e)) : m < n-e-c := by
  have mono := pairs_mono (ell_mono b hd (show e ≤ w-1 by omega))
  omega

/- Given the availability of an outside step on a no input, prove that
   no accepted no input can occur below the lower boundary either. -/
theorem extendSound {G : Type} (weight : G → Nat) (F H : G → Prop)
    (w b : Nat) (wb : w ≤ b)
    (within : ∀ x, w ≤ weight x → weight x ≤ b → H x → F x)
    (advance : ∀ x, weight x < w → ¬ F x →
      ∃ y, weight y = weight x + 1 ∧ ¬ F y ∧ (H x → H y)) :
    ∀ x, weight x ≤ b → H x → F x := by
  suffices ∀ j x, w-weight x ≤ j → weight x ≤ b → H x → F x by
    exact fun x => this w x (by omega)
  intro j
  induction j with
  | zero =>
    intro x dist
    exact within x (by omega)
  | succ j ih =>
    intro x dist size hit
    by_cases low : weight x < w
    · apply Classical.byContradiction
      intro no
      obtain ⟨y, hy, ny, lift⟩ := advance x low no
      exact ny (ih y (by omega) (by omega) (lift hit))
    · exact within x (by omega) size hit

#print axioms excess
#print axioms completions
#print axioms safe
#print axioms extendSound
end CountGuard
