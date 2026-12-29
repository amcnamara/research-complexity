import Std

/- The common clock and data invariant in projection.md.
   Indices of the Lean clock start at 0. A data time p is active at t >= p. -/
namespace ForcedPath
abbrev Clock (d : Nat) := Fin d → Bool
abbrev State (d : Nat) (I : Type) := Clock d × (I → Bool)
variable {d : Nat} {I : Type}

def atBit (a : Clock d) (j : Nat) : Bool :=
  if h : j < d then a ⟨j,h⟩ else false

def prefixOf (d t : Nat) : Clock d := fun i => decide (i.val < t)
def advance (a : Clock d) : Clock d :=
  fun i => if i.val = 0 then true else atBit a (i.val - 1)
def back (a : Clock d) : Clock d := fun i => a i && atBit a (i.val+1)

theorem prefix_at {t : Nat} (ht : t ≤ d) (j : Nat) :
    atBit (prefixOf d t) j = decide (j < t) := by
  unfold atBit prefixOf
  split
  · rfl
  · simp only [decide_eq_false (show ¬ j < t by omega)]

theorem back_prefix {t : Nat} (ht : t ≤ d) :
    back (prefixOf d t) = prefixOf d (t-1) := by
  funext i
  unfold back
  rw [prefix_at ht]
  apply Bool.eq_iff_iff.mpr <;> simp only [prefixOf, Bool.and_eq_true, decide_eq_true_eq]
  omega

theorem advance_prefix {t : Nat} (ht : t < d) :
    advance (prefixOf d t) = prefixOf d (t+1) := by
  funext i
  unfold advance
  rw [prefix_at (Nat.le_of_lt ht)]
  split
  · next h => simp [prefixOf, h]
  · apply Bool.eq_iff_iff.mpr
    simp only [prefixOf, decide_eq_true_eq]
    omega

private theorem segment (a : Clock d)
    (step : ∀ j, atBit a (j+1) = true → atBit a j = true)
    (i : Nat) (hi : i ≤ d) (init : ∀ j, j < i → atBit a j = true) :
    ∃ t, i ≤ t ∧ t ≤ d ∧ a = prefixOf d t := by
  by_cases h : i < d ∧ atBit a i = true
  · apply (show (∃ t, i+1 ≤ t ∧ t ≤ d ∧ a = prefixOf d t) → _ from
      fun ⟨t,l,u,e⟩ => ⟨t, by omega, u, e⟩)
    apply segment a step (i+1) h.1
    intro j hj
    by_cases e : j = i
    · exact e.symm ▸ h.2
    exact init j (by omega)
  have down : ∀ j, i ≤ j → atBit a j = true → atBit a i = true := by
    intro j hj
    obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hj
    induction k with
    | zero => exact id
    | succ k ih => exact fun b => ih (by omega) (step _ b)
  refine ⟨i, Nat.le_refl i, hi, ?_⟩
  funext j
  have hj : atBit a j.val = a j := by simp [atBit, j.isLt]
  apply Bool.eq_iff_iff.mpr <;> simp only [prefixOf, decide_eq_true_eq, ← hj]
  exact ⟨fun b => by
    by_cases l : j.val < i
    · exact l
    · exact False.elim (h ⟨by omega, down _ (by omega) b⟩), init _⟩
termination_by d-i
decreasing_by omega

theorem clock_fixed (hd : 0 < d) (a : Clock d) (h : advance (back a) = a) :
    ∃ t, 1 ≤ t ∧ t ≤ d ∧ a = prefixOf d t := by
  apply segment
  · intro j hj
    by_cases h1 : j+1 < d
    · have eqn := congrFun h ⟨j+1,h1⟩
      simp [advance, atBit, back, h1, show j < d by omega] at eqn hj ⊢
      rw [hj] at eqn
      simpa using eqn
    · simp [atBit, h1] at hj
  · exact hd
  · intro j hj
    have eqn := congrFun h ⟨0,hd⟩
    have e : j = 0 := by omega
    simpa [advance, atBit, e, hd] using eqn.symm

structure Schedule (d : Nat) (I : Type) where
  time : I → Nat
  value : I → Bool
  update : State d I → I → Bool

namespace Schedule
variable (q : Schedule d I)

def data (t : Nat) (i : I) := decide (q.time i ≤ t) && q.value i
def point (t : Nat) : State d I := (prefixOf d t, q.data t)
def S (u : State d I) : State d I := (advance u.1, q.update u)
def P (v : State d I) : State d I :=
  (back v.1, fun i => atBit v.1 (q.time i) && v.2 i)

def Stratified : Prop := ∀ t, t < d → ∀ x i,
    (∀ j, q.time j < q.time i → x j = q.data t j) →
    q.update (prefixOf d t,x) i = q.data (t+1) i

theorem pred_point {t : Nat} (lo : 0 < t) (ht : t ≤ d) : q.P (q.point t) = q.point (t-1) := by
  apply Prod.ext
  · exact back_prefix ht
  funext i
  change (atBit (prefixOf d t) (q.time i) && q.data t i) = q.data (t-1) i
  rw [prefix_at ht]
  apply Bool.eq_iff_iff.mpr
  simp only [data, Bool.and_eq_true, decide_eq_true_eq]
  by_cases h : q.value i = true <;> simp [h] <;> omega

theorem succ_point (h : q.Stratified) {t : Nat} (ht : t < d) :
    q.S (q.point t) = q.point (t+1) :=
  Prod.ext (advance_prefix ht) (funext fun i => h t ht (q.data t) i fun _ _ => rfl)

theorem edges (hd : 0 < d) (h : q.Stratified) (u v : State d I) :
    (q.S u = v ∧ q.P v = u) ↔
      ∃ t, t < d ∧ u = q.point t ∧ v = q.point (t+1) := by
  constructor
  · rintro ⟨hs,hp⟩
    subst u
    obtain ⟨t,lo,hi,clk⟩ := clock_fixed hd v.1 (congrArg Prod.fst hs)
    have values : ∀ k, ∀ i, q.time i = k → v.2 i = q.data t i := by
      intro k
      induction k using Nat.strongRecOn with
      | ind k ih =>
        intro i ei
        have ep : (q.P v).1 = prefixOf d (t-1) := by
          change back v.1 = _
          rw [clk, back_prefix hi]
        have up := h (t-1) (by omega) (q.P v).2 i (by
          intro j hj
          have prev := ih (q.time j) (by omega) j rfl
          change (atBit v.1 (q.time j) && v.2 j) = _
          rw [clk, prev]
          exact congrFun (congrArg Prod.snd (q.pred_point lo hi)) j)
        rw [← ep, show t-1+1 = t by omega] at up
        exact (congrFun (congrArg Prod.snd hs) i).symm.trans up
    have ev : v = q.point t := Prod.ext clk (funext fun i => values _ i rfl)
    exact ⟨t-1, by omega, by rw [ev, q.pred_point lo hi], by rwa [show t-1+1 = t by omega]⟩
  · rintro ⟨t,ht,rfl,rfl⟩
    exact ⟨q.succ_point h ht, q.pred_point (by omega : 0 < t+1) ht⟩
end Schedule
#print axioms Schedule.edges
end ForcedPath
