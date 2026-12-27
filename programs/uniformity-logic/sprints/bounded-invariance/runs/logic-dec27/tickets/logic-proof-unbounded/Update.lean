import Std

namespace Update

-- X is the graph carrier and I indexes only the selected good selectors.
-- Read d for the digit vector and V for the possible values at one place.
variable {X I V : Type} (A B C : X → Prop) (E : X → X → Prop)
    (owns : X → I → Prop) (d : X → I → V)

-- The intermediate B and C points must be common to all projections.
theorem writeOne
    (privateOwner : ∀ y, B y → ∀ i j, owns y i → owns y j → i = j)
    (offer : ∀ x, A x → ∀ i v, ∃ y, B y ∧ E x y ∧ owns y i ∧ d y i = v)
    (next : ∀ y, B y → ∃ z, C z ∧ E y z)
    (back : ∀ z, C z → ∃ w, A w ∧ E z w)
    (hold : ∀ x y, A x → B y → E x y → ∀ j, ¬ owns y j → d y j = d x j)
    (copy : ∀ y z, B y → C z → E y z → ∀ j, d z j = d y j)
    (read : ∀ z w, C z → A w → E z w → ∀ j, d w j = d z j) :
    ∀ x, A x → ∀ i v, ∃ w, A w ∧ d w i = v ∧ ∀ j, i ≠ j → d w j = d x j := by
  intro x h i v
  obtain ⟨y, by', xy, owner, wrote⟩ := offer x h i v
  obtain ⟨z, cz, yz⟩ := next y by'
  obtain ⟨w, aw, zw⟩ := back z cz
  have through (j : I) : d w j = d y j :=
    (read z w cz aw zw j).trans (copy y z by' cz yz j)
  refine ⟨w, aw, (through i).trans wrote, ?_⟩
  intro j different
  exact (through j).trans (hold x y h by' xy j
    (fun owner' => different (privateOwner y by' i j owner owner')))

theorem allVectors (seed : ∃ x, A x)
    (update : ∀ x, A x → ∀ i v, ∃ w, A w ∧ d w i = v ∧ ∀ j, i ≠ j → d w j = d x j)
    (indices : List I) (full : ∀ i, i ∈ indices) (target : I → V) :
    ∃ x, A x ∧ d x = target := by
  classical
  have partialResult (xs : List I) : ∃ x, A x ∧ ∀ i ∈ xs, d x i = target i := by
    induction xs with
    | nil =>
      obtain ⟨x, h⟩ := seed
      exact ⟨x, h, by simp⟩
    | cons i xs ih =>
      obtain ⟨x, ax, matchesList⟩ := ih
      obtain ⟨y, ay, wrote, kept⟩ := update x ax i (target i)
      refine ⟨y, ay, ?_⟩
      intro j hj
      by_cases eq : i = j
      · exact eq ▸ wrote
      · exact (kept j eq).trans (matchesList j ((List.mem_cons.mp hj).resolve_left (Ne.symm eq)))
  obtain ⟨x, ax, h⟩ := partialResult indices
  exact ⟨x, ax, funext fun i => h i (full i)⟩

-- A finite list of graph points cannot supply more distinct vectors than
-- its own length. No assumption that the list has distinct entries.
theorem lower {Y : Type} (vectors rows : List Y) (unique : vectors.Nodup)
    (haveAll : ∀ y ∈ vectors, y ∈ rows) : vectors.length ≤ rows.length := by
  classical
  induction vectors generalizing rows with
  | nil => simp
  | cons y ys ih =>
    obtain ⟨absent, tail⟩ := List.nodup_cons.mp unique
    have inside := haveAll y (by simp)
    have rest : ys.length ≤ (rows.erase y).length := by
      apply ih _ tail
      intro z hz
      have ne : z ≠ y := fun h => absent (h ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (haveAll z (by simp [hz]))
    rw [List.length_erase_of_mem inside] at rest
    have := List.length_pos_of_mem inside
    rw [List.length_cons]
    omega

-- The hypothesis comes from the graph lower bound for a successful
-- positive count. The conclusion is the rate test including zero counts.
theorem rate (n r k : Nat) (positive : n ≠ 0) (forced : 0 < k → 2^(r*k) ≤ n) :
    r*k ≤ n.log2 := by
  by_cases pos : 0 < k
  · exact Nat.le_of_not_gt fun smaller =>
      (Nat.not_lt.mpr (forced pos)) ((Nat.log2_lt positive).mp smaller)
  · have : k = 0 := by omega
    simp [this]

#print axioms writeOne
#print axioms allVectors
#print axioms lower
#print axioms rate
end Update
