import Std

/-! Per-site implications and score bounds for the four-tag instance.
    Tag definitions adapted from sn-bipartite/Six.lean at
    21e4134853ff220859d9bb89e6c5089adfaff0f1.
    We restrict to a data pivot, so guard at a pivotal tag is the old bit. -/
namespace RandomScore

abbrev V := Fin 4
abbrev Tag := V → Prop
def sub (x y : Tag) := ∀ k, x k → y k
def K (t : Tag) := ∃ i j k, i ≠ j ∧ j ≠ k ∧ i ≠ k ∧ t i ∧ t j ∧ t k
def L (t : Tag) := ∃ i, t i
def guard (g : Prop) (t : Tag) := K t ∨ (g ∧ L t)

abbrev Vec := V → Tag → Prop
def mono (b : Vec) := ∀ i ⦃t u⦄, sub t u → b i t → b i u
def single (k : V) : Tag := fun v => v = k
def pair (i j : V) : Tag := fun v => v = i ∨ v = j
def image (b : Vec) (t : Tag) (i j : V) : Tag :=
  fun v => if v = i ∨ v = j then ¬b v t else t v

theorem small (i j : V) : ¬K (pair i j) := by
  rintro ⟨p,q,r,pq,qr,pr,hp,hq,hr⟩
  rcases hp with (rfl | rfl) <;> rcases hq with (rfl | rfl) <;>
    rcases hr with (rfl | rfl) <;> simp_all



variable {g : Prop} {b : Vec}

def passes (g : Prop) (b : Vec) (t : Tag) (i j : V) :=
  guard g (image b t i j) ↔ guard g t

theorem low (k i j : V) (ki : k ≠ i) (kj : k ≠ j) (ij : i ≠ j) (off : ¬g)
    (pass : passes g b (single k) i j) :
    b i (single k) ∨ b j (single k) := by
  have nk : ¬K (single k) := small k k ∘ fun ⟨r,s,t,u,v,w,x,y,z⟩ =>
    ⟨r,s,t,u,v,w,.inl x,.inl y,.inl z⟩
  by_cases bi : b i (single k)
  · exact .inl bi
  right
  apply Classical.byContradiction
  intro bj
  have hit : K (image b (single k) i j) :=
    ⟨k,i,j,ki,ij,kj, by simp [image,ki,kj,single], by simp [image,bi], by simp [image,bj]⟩
  exact (pass.mp (.inl hit)).elim nk (fun h => off h.1)


theorem high (i j : V) (pos : mono b) (hg : g)
    (pass : passes g b (pair i j) i j) : b i (single j) → ¬ b j (single i) := by
  intro bi bj
  have pi : b i (pair i j) := pos i (fun _ h => .inr h) bi
  have pj : b j (pair i j) := pos j (fun _ h => .inl h) bj
  have empty : ¬L (image b (pair i j) i j) := by
    rintro ⟨v,h⟩
    by_cases vi : v = i
    · subst v; simp [image,pi] at h
    by_cases vj : v = j
    · subst v; simp [image,pj] at h
    simp [image,vi,vj,pair] at h
  have l : L (pair i j) := ⟨i,.inl rfl⟩
  rcases pass.mpr (.inr ⟨hg,l⟩) with ⟨u,v,w,_,_,_,hu,_⟩ | ⟨_,hl⟩
  · exact empty ⟨u,hu⟩
  · exact empty hl


def weight (j : Bool) : Nat := if j then 1 else 0
def row (a b c : Bool) := weight (a || b) + weight (a || c) + weight (b || c)

theorem rowBound (a b c : Bool) :
    row a b c ≤ 1 + weight a + weight b + weight c ∧ row a b c ≤ 3 := by
  cases a <;> cases b <;> cases c <;> decide

theorem pairBound (a b : Bool) : weight a + weight b ≤ 1 + weight (a && b) := by
  cases a <;> cases b <;> decide

-- Write the twelve off-diagonal entries in row-major order.
def score (a b c d e f g h i j k l : Bool) :=
  row a b c + row d e f + row g h i + row j k l
def collisions (a b c d e f g h i j k l : Bool) :=
  weight (a && d) + weight (b && g) + weight (c && j) +
  weight (e && h) + weight (f && k) + weight (i && l)

theorem bound (a b c d e f g h i j k l : Bool) :
    score a b c d e f g h i j k l ≤ 10 + collisions a b c d e f g h i j k l ∧
    score a b c d e f g h i j k l ≤ 12 := by
  have r0 := rowBound a b c
  have r1 := rowBound d e f
  have r2 := rowBound g h i
  have r3 := rowBound j k l
  have ad := pairBound a d
  have bg := pairBound b g
  have cj := pairBound c j
  have eh := pairBound e h
  have fk := pairBound f k
  have il := pairBound i l
  unfold score collisions
  omega

theorem twoCuts (s r : Nat) (hs : s ≤ 10 + r) (cap : s ≤ 12) :
    let z := (if 11 ≤ s then 1 else 0) + (if 12 ≤ s then 1 else 0)
    z ≤ r ∧ 2 - z ≤ 12 - s := by
  dsimp
  split <;> split <;> omega

-- The heavy atom and exact nine-draw cutoff need only integer arithmetic.
theorem discrete (m failed : Nat) (notNine : ¬9 ∣ m)
    (succeeds : 9 * failed ≤ m) : 9 * failed + 1 ≤ m := by
  omega

#print axioms low
#print axioms high
#print axioms bound
#print axioms twoCuts
#print axioms discrete

end RandomScore
