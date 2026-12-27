import Std

namespace Twin
variable {V I K : Type} (edge : V → V → Bool) (kind : I → V → K)

def possible (p : V) (i : I) (h : Bool) :=
  ∃ z, z ≠ p ∧ kind i z = kind i p ∧ edge p z = h

def good (p : V) (h : Bool) := ∀ i, possible edge kind p i h

-- A forbidding view for false and a forbidding view for true isolate p.
theorem isolated (p : V) (bad : ¬∃ h, good edge kind p h) :
    ∃ i j, ∀ z, kind i z = kind i p → kind j z = kind j p → z = p := by
  have miss : ∀ h, ∃ i, ¬possible edge kind p i h := by
    intro h
    apply Classical.byContradiction
    intro no
    apply bad
    exact ⟨h, fun i => Classical.byContradiction fun absent => no ⟨i, absent⟩⟩
  obtain ⟨i, ni⟩ := miss false
  obtain ⟨j, nj⟩ := miss true
  refine ⟨i, j, ?_⟩
  intro z a b
  by_cases e : z = p
  · exact e
  cases c : edge p z with
  | false => exact (ni ⟨z,e,a,c⟩).elim
  | true => exact (nj ⟨z,e,b,c⟩).elim

-- Injection from a duplicate-free list into a list of available slots.
theorem slots {X Y : Type} (xs : List X) (ys : List Y) (f : X → Y)
    (nd : xs.Nodup) (inside : ∀ x ∈ xs, f x ∈ ys)
    (inj : ∀ x ∈ xs, ∀ y ∈ xs, f x = f y → x = y) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨notin, tail⟩ := List.nodup_cons.mp nd
    have mem := inside x (by simp)
    have small : xs.length ≤ (ys.erase (f x)).length := by
      refine ih _ tail ?_ ?_
      · intro y hy
        have ne : f y ≠ f x := by
          intro eq
          have e := inj y (by simp [hy]) x (by simp) eq
          exact notin (e ▸ hy)
        exact (List.mem_erase_of_ne ne).mpr (inside y (by simp [hy]))
      · intro y hy z hz
        exact inj y (by simp [hy]) z (by simp [hz])
    rw [List.length_erase_of_mem mem] at small
    have pos := List.length_pos_of_mem mem
    rw [List.length_cons]
    omega

def pairs {X Y : Type} (xs : List X) (ys : List Y) :=
  xs.flatMap fun x => ys.map fun y => (x,y)

theorem cap {X Y : Type} (xs : List X) (ys : List Y) :
    (pairs xs ys).length = xs.length * ys.length := by
  induction xs with
  | nil => simp [pairs]
  | cons x xs ih =>
    unfold pairs at *
    rw [List.flatMap_cons, List.length_append, List.length_map, ih,
        List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem place {X Y : Type} {xs : List X} {ys : List Y} {x : X} {y : Y}
    (a : x ∈ xs) (b : y ∈ ys) : (x,y) ∈ pairs xs ys :=
  List.mem_flatMap.mpr ⟨x, a, List.mem_map.mpr ⟨y,b,rfl⟩⟩

-- xs lists unmarked points. Roots and types range over finite lists.
theorem copyable (xs : List V) (roots : List I) (types : List K)
    (nd : xs.Nodup) (allI : ∀ i, i ∈ roots) (allK : ∀ k, k ∈ types)
    (big : roots.length * roots.length * (types.length * types.length) < xs.length) :
    ∃ p ∈ xs, ∃ h, good edge kind p h := by
  classical
  apply Classical.byContradiction
  intro no
  have iso := fun (p : V) (hp : p ∈ xs) =>
    isolated edge kind p (fun ok => no ⟨p, hp, ok⟩)
  let i := fun p hp => (iso p hp).choose
  let j := fun p hp => (iso p hp).choose_spec.choose
  obtain ⟨p, hp⟩ := List.exists_mem_of_length_pos (Nat.lt_of_le_of_lt (Nat.zero_le _) big)
  let code := fun (x : V) (hx : x ∈ xs) =>
    ((i x hx,j x hx), (kind (i x hx) x, kind (j x hx) x))
  let f := fun x => if h : x ∈ xs then code x h else code p hp
  have bound : xs.length ≤ (pairs (pairs roots roots) (pairs types types)).length := by
    refine slots xs _ f nd ?_ ?_
    · intro x hx
      simp only [f, dif_pos hx, code]
      exact place (place (allI _) (allI _)) (place (allK _) (allK _))
    · intro x hx y hy eq
      simp only [f, dif_pos hx, dif_pos hy, code, Prod.mk.injEq] at eq
      apply Eq.symm
      apply (iso x hx).choose_spec.choose_spec y
      · change kind (i x hx) y = kind (i x hx) x
        rw [eq.2.1, eq.1.1]
      · change kind (j x hx) y = kind (j x hx) x
        rw [eq.2.2, eq.1.2]
  rw [cap,cap,cap] at bound
  exact Nat.not_le.mpr big bound

-- Option.none is the new vertex. All old incidences except the diagonal
-- of p are copied. A witness test sees equality, the pair bit and types.
def proj (p : V) : Option V → V
  | none => p
  | some x => x

noncomputable def extend (p : V) (h : Bool) (x y : Option V) : Bool := by
  classical
  exact if x = y then edge (proj p x) (proj p y)
         else if proj p x = proj p y then h else edge (proj p x) (proj p y)

theorem witnesses (p : V) (h : Bool) (ok : good edge kind p h)
    (i : I) (x : Option V) (test : K → K → Prop → Bool → Prop) :
    (∃ y, test (kind i (proj p x)) (kind i (proj p y)) (x=y) (extend edge p h x y)) ↔
    ∃ z, test (kind i (proj p x)) (kind i z) (proj p x=z) (edge (proj p x) z) := by
  classical
  constructor
  · rintro ⟨y, a⟩
    by_cases same : x = y
    · subst y
      exact ⟨proj p x, by simpa [extend] using a⟩
    by_cases collision : proj p x = proj p y
    · have xp : proj p x = p := by
        cases x <;> cases y <;> simp_all [proj]
      obtain ⟨z, ne, t, e⟩ := ok i
      refine ⟨z, ?_⟩
      have yp := collision.symm.trans xp
      simpa [extend, same, xp, yp, t, e, Ne.symm ne] using a
    · exact ⟨proj p y, by simpa [extend, same, collision] using a⟩
  · rintro ⟨z, a⟩
    by_cases e : proj p x = z
    · subst z
      exact ⟨x, by simpa [extend] using a⟩
    have ne : x ≠ some z := fun eq => e (by rw [eq]; rfl)
    have pos : proj p (some z) = z := rfl
    exact ⟨some z, by simpa [extend, pos, ne, e] using a⟩

#print axioms isolated
#print axioms copyable
#print axioms witnesses
end Twin
