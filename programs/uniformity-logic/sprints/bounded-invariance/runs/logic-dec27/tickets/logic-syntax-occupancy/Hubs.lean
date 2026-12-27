import Std

namespace ShortRoutes

/-- Shortest distance of one reachable hub, with incoming and
    outgoing path length bounds. -/
structure Hub where
  d : Nat
  r : Nat
  s : Nat

def slots (c : Hub) : List Nat :=
  (List.range (c.r+c.s+1)).map (fun i => c.d-c.r+i)

/-- Arcs along the return path use only the directed triangle inequality. -/
inductive Chain (hs : List Hub) : Hub → Hub → Prop
  | atHub (c) (inside : c ∈ hs) : Chain hs c c
  | via (b c a) (inside : b ∈ hs) (arc : c.d ≤ b.d+b.s+1+c.r)
      (back : Chain hs c a) : Chain hs b a

def covered (hs : List Hub) (t : Nat) :=
  ∃ a b, b.d ≤ t+b.r ∧ t ≤ a.d+a.s ∧ Chain hs b a

theorem near (c : Hub) (t : Nat) (hi : c.d ≤ t+c.r) (lo : t ≤ c.d+c.s) :
    t ∈ slots c :=
  List.mem_map.mpr ⟨t-(c.d-c.r), List.mem_range.mpr (by omega), by omega⟩

theorem hit {hs : List Hub} {t : Nat} (cv : covered hs t) :
    t ∈ hs.flatMap slots := by
  obtain ⟨a, b, hi, lo, path⟩ := cv
  apply List.mem_flatMap.mpr
  induction path with
  | atHub c inside => exact ⟨c, inside, near c t hi lo⟩
  | via b c a inside arc _ ih =>
    by_cases now : t ≤ b.d+b.s
    · exact ⟨b, inside, near b t hi now⟩
    · exact ih (by omega) lo

theorem length_bound (xs ys : List Nat) (fresh : xs.Nodup) (incl : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨unique, tail⟩ := List.nodup_cons.mp fresh
    have used := incl List.mem_cons_self
    have sub : xs ⊆ ys.erase a := by
      intro b hb
      have ne : b ≠ a := fun eq => unique (eq ▸ hb)
      exact (List.mem_erase_of_ne ne).mpr (incl (List.mem_cons_of_mem _ hb))
    have h := ih _ tail sub
    rw [List.length_erase_of_mem used] at h
    have := List.length_pos_of_mem used
    simp only [List.length_cons]
    omega

theorem total (hs : List Hub) :
    (hs.flatMap slots).length = (hs.map (fun c => c.r+c.s+1)).sum := by
  induction hs with
  | nil => rfl
  | cons c cs ih =>
    rw [List.flatMap_cons, List.length_append, ih]
    simp [slots]

theorem charge (hs : List Hub) (times : List Nat) (distinct : times.Nodup)
    (witness : ∀ t ∈ times, covered hs t) :
    times.length ≤ (hs.map (fun c => c.r+c.s+1)).sum := by
  rw [← total]
  exact length_bound _ _ distinct (fun {_} mem => hit (witness _ mem))

#print axioms hit
#print axioms charge

end ShortRoutes
