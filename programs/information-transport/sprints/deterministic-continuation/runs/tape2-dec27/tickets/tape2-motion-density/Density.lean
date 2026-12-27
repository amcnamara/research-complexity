import Std

/- A schedule contains one entry per move. Some departures are tagged with
   the site they pay. A common projection allows arbitrary extra moves,
   with no synchronization across runs. -/
namespace MarkerDensity

variable {Site : Type} [DecidableEq Site]

private def mass (sites events : List Site) : Nat :=
  (sites.map fun x => events.count x).sum

private theorem mass_cons (x : Site) (xs events : List Site) :
    mass (x :: xs) events = events.count x + mass xs events := by
  simp [mass]

private theorem one_move (sites : List Site) (hd : sites.Nodup)
    (x : Site) (events : List Site) :
    mass sites (x :: events) = mass sites events + if x ∈ sites then 1 else 0 := by
  induction sites with
  | nil => simp [mass]
  | cons y ys ih =>
    obtain ⟨hy, hys⟩ := List.nodup_cons.mp hd
    rw [mass_cons, mass_cons, ih hys, List.count_cons]
    by_cases h : x = y
    · subst x
      simp [hy, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]
    · simp [h, Nat.add_assoc]

private theorem capacity (sites : List Site) (hd : sites.Nodup) (events : List Site) :
    mass sites events ≤ events.length := by
  induction events with
  | nil =>
    induction sites with
    | nil => simp [mass]
    | cons x xs ih =>
      rw [mass_cons]
      simpa using ih (List.nodup_cons.mp hd).2
  | cons x xs ih =>
    rw [one_move _ hd, List.length_cons]
    split <;> omega

def remaining (sites events : List Site) (q : Nat) : List Site :=
  sites.filter fun x => decide (2 * events.count x < q)

private theorem accounting (sites events : List Site) (q : Nat) :
    sites.length * q ≤ (remaining sites events q).length * q + 2 * mass sites events := by
  induction sites with
  | nil => simp [mass]
  | cons x xs ih =>
    rw [mass_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    by_cases h : 2 * events.count x < q
    · have eq : remaining (x :: xs) events q = x :: remaining xs events q := by
        simp [remaining, h]
      rw [eq, List.length_cons, Nat.add_mul, Nat.one_mul]
      omega
    · have eq : remaining (x :: xs) events q = remaining xs events q := by
        simp [remaining, h]
      rw [eq]
      omega

private theorem projected_prefix (moves : List (Option Site)) (common : List Site)
    (hp : moves.filterMap id = common) (x : Site) {k K : Nat} (hk : k ≤ K) :
    ((moves.take k).filterMap id).count x ≤ (common.take K).count x := by
  let front := (moves.take k).filterMap id
  let rest := (moves.drop k).filterMap id
  have h : front ++ rest = common := by
    unfold front rest
    rw [← List.filterMap_append, List.take_append_drop, hp]
  have short : front.length ≤ K :=
    Nat.le_trans (List.length_filterMap_le _ _) (Nat.le_trans (List.length_take_le _ _) hk)
  rw [← h, show K = front.length + (K - front.length) from by omega,
      List.take_append, List.count_append]
  exact Nat.le_add_right _ _

/-- One fixed collection works for every schedule having the indicated
    common ordered sublist. The 'cleared' predicate can include all
    stationary edits through the pause following the k-th move. -/
theorem common_collection (sites common : List Site) (hd : sites.Nodup)
    {q K : Nat} (hq : 0 < q) (hk : 4 * K ≤ sites.length * q)
    (paid : ∀ x ∈ sites, common.count x = q) :
    ∃ keep : List Site, List.Sublist keep sites ∧ sites.length ≤ 2 * keep.length ∧
      ∀ x ∈ keep, ∀ (moves : List (Option Site)), moves.filterMap id = common →
      ∀ k ≤ K, ∀ cleared : Prop,
        (cleared → q ≤ ((moves.take k).filterMap id).count x) →
        ¬cleared ∧ q < 2 * ((moves.drop k).filterMap id).count x := by
  let keep := remaining sites (common.take K) q
  refine ⟨keep, List.filter_sublist, ?_, ?_⟩
  · have cost : sites.length * q ≤ keep.length * q + 2 * mass sites (common.take K) :=
      accounting _ _ _
    have cap := Nat.le_trans (capacity sites hd (common.take K)) (List.length_take_le _ _)
    apply Nat.le_of_mul_le_mul_right _ hq
    rw [Nat.mul_assoc]
    omega
  · intro x hx moves hp k hle cleared past
    obtain ⟨mem, low⟩ := List.mem_filter.mp hx
    have small : 2 * (common.take K).count x < q := of_decide_eq_true low
    have budget := projected_prefix moves common hp x hle
    have total := paid x mem
    have splitCount : ((moves.take k).filterMap id).count x +
        ((moves.drop k).filterMap id).count x = q := by
      rw [← List.count_append, ← List.filterMap_append, List.take_append_drop, hp, total]
    constructor
    · exact fun h => by have := past h; omega
    · omega

#print axioms common_collection

end MarkerDensity
