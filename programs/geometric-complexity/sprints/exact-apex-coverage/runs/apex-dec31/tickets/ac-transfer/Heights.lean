import Std

/-!
Count the union of changes across physical maxima from the one-sided
slope laws of a convex piecewise affine function. Heights can have any
type with a strict comparison. No separation scale is assumed.
-/
namespace ApexHeights

structure Wire (α : Type) [LT α] where
  low : Nat
  high : Nat
  nonempty : low ≤ high
  changes : α → Bool
  before : α → Nat
  after : α → Nat
  jump : ∀ a, changes a = true →
    low ≤ before a ∧ before a < after a ∧ after a ≤ high
  ordered : ∀ a b, a < b → changes a = true → changes b = true → after a ≤ before b

variable {α : Type} [LT α]

def width (w : Wire α) := w.high - w.low

private theorem progression (w : Wire α) (hs : List α) (m : Nat)
    (inOrder : hs.Pairwise (· < ·)) (allHit : ∀ a ∈ hs, w.changes a = true)
    (lim : m ≤ w.high) (base : ∀ a ∈ hs, m ≤ w.before a) :
    m + hs.length ≤ w.high := by
  induction hs generalizing m with
  | nil => simpa using lim
  | cons a rest ih =>
    obtain ⟨first, sorted⟩ := List.pairwise_cons.mp inOrder
    have hit := allHit a (by simp)
    have other : ∀ b ∈ rest, w.changes b = true :=
      fun b hb => allHit b (List.mem_cons_of_mem a hb)
    have lo := base a (by simp)
    obtain ⟨_, lt, hi⟩ := w.jump a hit
    have tail := ih (w.after a) sorted other hi
      (fun b hb => w.ordered a b (first b hb) hit (other b hb))
    rw [List.length_cons]
    omega

theorem wire_count (w : Wire α) (hs : List α) (sorted : hs.Pairwise (· < ·)) :
    (hs.filter w.changes).length ≤ width w := by
  have hit : ∀ a ∈ hs.filter w.changes, w.changes a = true :=
    fun _ ha => (List.mem_filter.mp ha).2
  have h := progression w _ w.low (sorted.filter w.changes) hit w.nonempty
    (fun a ha => (w.jump a (hit a ha)).1)
  unfold width
  omega

omit [LT α] in
private theorem parts (p : α → Bool) (hs : List α) :
    (hs.filter p).length + (hs.filter fun x => !p x).length = hs.length := by
  induction hs with
  | nil => rfl
  | cons a rest ih =>
    cases eq : p a <;> simp [List.filter_cons, eq] <;> omega

/-- The list of heights need not record which maximum changes.
    More than one maximum may change at the same height. -/
theorem union_count (ws : List (Wire α)) (hs : List α)
    (sorted : hs.Pairwise (· < ·))
    (covered : ∀ a ∈ hs, ∃ w ∈ ws, w.changes a = true) :
    hs.length ≤ (ws.map width).sum := by
  induction ws generalizing hs with
  | nil =>
    cases hs with
    | nil => simp
    | cons a rest => simpa using covered a (by simp)
  | cons w rest ih =>
    let skip := fun a => !w.changes a
    have more : ∀ a ∈ hs.filter skip, ∃ v ∈ rest, v.changes a = true := by
      intro a ha
      obtain ⟨mem, miss⟩ := List.mem_filter.mp ha
      obtain ⟨v, hv, hit⟩ := covered a mem
      rcases List.mem_cons.mp hv with eq | hv
      · subst v
        simp [skip, hit] at miss
      · exact ⟨v, hv, hit⟩
    have tail := ih _ (sorted.filter skip) more
    have one := wire_count w hs sorted
    have split : (hs.filter w.changes).length + (hs.filter skip).length = hs.length :=
      parts w.changes hs
    simp only [List.map_cons, List.sum_cons]
    omega

theorem uniform_count (ws : List (Wire α)) (hs : List α) (H : Nat)
    (sorted : hs.Pairwise (· < ·))
    (covered : ∀ a ∈ hs, ∃ w ∈ ws, w.changes a = true)
    (cap : ∀ w ∈ ws, w.high ≤ H) :
    hs.length ≤ ws.length * H := by
  apply Nat.le_trans (union_count ws hs sorted covered)
  clear covered
  induction ws with
  | nil => simp
  | cons w rest ih =>
    have top := cap w (by simp)
    have bound := ih (fun v hv => cap v (List.mem_cons_of_mem w hv))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    have head : width w ≤ H := by unfold width; omega
    omega

/-- Each position represents an input, a sum or a maximum. For a sum we
    need only the fact that two locally affine children stay locally affine. -/
structure Graph (α : Type) [LT α] where
  maxima : List (Wire α)
  changes : Nat → α → Bool
  rules : ∀ g,
    (∀ a, changes g a = false) ∨
    (∃ i j, i < g ∧ j < g ∧ ∀ a, changes g a = true →
      changes i a = true ∨ changes j a = true) ∨
    (∃ w ∈ maxima, changes g = w.changes)

theorem first_change (G : Graph α) (a : α) (g : Nat) (h : G.changes g a = true) :
    ∃ w ∈ G.maxima, w.changes a = true := by
  induction g using Nat.strongRecOn with
  | ind g ih =>
    rcases G.rules g with input | ⟨i, j, hi, hj, rule⟩ | ⟨w, hw, eq⟩
    · simp [input a] at h
    · rcases rule a h with left | right
      · exact ih i hi left
      · exact ih j hj right
    · exact ⟨w, hw, eq ▸ h⟩

theorem graph_count (G : Graph α) (hs : List α) (H : Nat)
    (sorted : hs.Pairwise (· < ·))
    (actual : ∀ a ∈ hs, ∃ g, G.changes g a = true)
    (cap : ∀ w ∈ G.maxima, w.high ≤ H) :
    hs.length ≤ G.maxima.length * H := by
  apply uniform_count G.maxima hs H sorted _ cap
  intro a ha
  obtain ⟨g, h⟩ := actual a ha
  exact first_change G a g h

#print axioms wire_count
#print axioms union_count
#print axioms uniform_count
#print axioms first_change
#print axioms graph_count

end ApexHeights
