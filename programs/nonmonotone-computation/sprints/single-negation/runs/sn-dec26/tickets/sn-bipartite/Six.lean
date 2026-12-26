import Std

/-! Four new tag bits. Only the four active outputs of the common vector
    and tests on pairs of these bits are required in the lower direction. -/
namespace SixPairs

abbrev V := Fin 4
abbrev Tag := V → Prop
def sub (x y : Tag) := ∀ k, x k → y k
def K (t : Tag) := ∃ i j k, i ≠ j ∧ j ≠ k ∧ i ≠ k ∧ t i ∧ t j ∧ t k
def L (t : Tag) := ∃ i, t i
def guard (g : Prop) (t : Tag) := K t ∨ (g ∧ L t)
def head (a d : Prop) (t : Tag) (z : Prop) := a ∨ K t ∨ (d ∧ L t ∧ z)
def full (a d g : Prop) (t : Tag) := head a d t (¬guard g t)
def pivot (a d : Prop) (t : Tag) := ¬head a d t False ∧ head a d t True

theorem total (a d g : Prop) (t : Tag) :
    full a d g t ↔ a ∨ K t ∨ ((a ∨ (d ∧ ¬g)) ∧ L t) := by
  constructor
  · rintro (h | h | ⟨hd, l, ng⟩)
    · exact .inl h
    · exact .inr (.inl h)
    · exact .inr (.inr ⟨.inr ⟨hd, fun r => ng (.inr ⟨r,l⟩)⟩, l⟩)
  · rintro (h | h | ⟨h | ⟨hd, ng⟩, l⟩)
    · exact .inl h
    · exact .inr (.inl h)
    · exact .inl h
    · by_cases kt : K t
      · exact .inr (.inl kt)
      · exact .inr (.inr ⟨hd, l, fun r => r.elim kt (fun z => ng z.1)⟩)

theorem increasing {a d g a' d' g' : Prop} {t t' : Tag}
    (ma : a → a') (mf : a ∨ (d ∧ ¬g) → a' ∨ (d' ∧ ¬g')) (mt : sub t t') :
    full a d g t → full a' d' g' t' := by
  rw [total, total]
  rintro (ha | ⟨i,j,k,ij,jk,ik,ti,tj,tk⟩ | ⟨f,i,ti⟩)
  · exact .inl (ma ha)
  · exact .inr (.inl ⟨i,j,k,ij,jk,ik,mt i ti,mt j tj,mt k tk⟩)
  · exact .inr (.inr ⟨mf f, i, mt i ti⟩)

theorem pivots (a d : Prop) (t : Tag) :
    pivot a d t ↔ (¬a ∧ d) ∧ ¬K t ∧ L t := by
  constructor
  · rintro ⟨no, yes⟩
    have na : ¬a := fun r => no (.inl r)
    have nk : ¬K t := fun r => no (.inr (.inl r))
    have h := ((Or.resolve_left yes na).resolve_left nk)
    exact ⟨⟨na,h.1⟩,nk,h.2.1⟩
  · rintro ⟨⟨na,hd⟩, nk,l⟩
    exact ⟨fun h => h.elim na (fun o => o.elim nk (fun r => r.2.2)),
      .inr (.inr ⟨hd,l,trivial⟩)⟩

-- Fix the data input. Each active output remains monotone in the tags.
abbrev Vec := V → Tag → Prop
def mono (b : Vec) := ∀ i ⦃t u⦄, sub t u → b i t → b i u
def single (k : V) : Tag := fun v => v = k
def pair (i j : V) : Tag := fun v => v = i ∨ v = j
def image (b : Vec) (t : Tag) (i j : V) : Tag :=
  fun v => if v = i ∨ v = j then ¬b v t else t v
def passes (a d g : Prop) (b : Vec) :=
  ∀ t, pivot a d t → ∀ i j, i ≠ j → (guard g (image b t i j) ↔ guard g t)
def J (b : Vec) := ∀ k i j : V, k ≠ i → k ≠ j → i ≠ j → b i (single k) ∨ b j (single k)

theorem positive {b b' : Vec} (le : ∀ i t, b i t → b' i t) : J b → J b' :=
  fun h k i j ki kj ij => (h k i j ki kj ij).imp (le i _) (le j _)

theorem small (i j : V) : ¬K (pair i j) := by
  rintro ⟨p,q,r,pq,qr,pr,hp,hq,hr⟩
  rcases hp with (rfl | rfl) <;> rcases hq with (rfl | rfl) <;>
    rcases hr with (rfl | rfl) <;> simp_all


variable {a d g : Prop} {b : Vec}

theorem low (p : ¬a ∧ d) (pass : passes a d g b) (lowG : ¬g) : J b := by
  intro k i j ki kj ij
  have nk : ¬K (single k) := small k k ∘ fun ⟨r,s,t,u,v,w,x,y,z⟩ =>
    ⟨r,s,t,u,v,w,.inl x,.inl y,.inl z⟩
  have pk := (pivots a d (single k)).mpr ⟨p,nk,k,rfl⟩
  by_cases bi : b i (single k)
  · exact .inl bi
  right
  apply Classical.byContradiction
  intro bj
  have hit : K (image b (single k) i j) :=
    ⟨k,i,j,ki,ij,kj, by simp [image,ki,kj,single], by simp [image,bi], by simp [image,bj]⟩
  exact ((pass _ pk i j ij).mp (.inl hit)).elim nk (fun h => lowG h.1)

theorem high (p : ¬a ∧ d) (pos : mono b) (pass : passes a d g b) (hg : g)
    (i j : V) (ij : i ≠ j) : b i (single j) → ¬ b j (single i) := by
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
  have pp := (pivots a d _).mpr ⟨p,small i j,l⟩
  rcases (pass _ pp i j ij).mpr (.inr ⟨hg,l⟩) with ⟨u,v,w,_,_,_,hu,_⟩ | ⟨_,hl⟩
  · exact empty ⟨u,hu⟩
  · exact empty hl

-- If two different entries in row k are set, their rows must both
-- set each other, contradicting the high test on that pair.
theorem conflict (oneWay : ∀ i j, i ≠ j → b i (single j) → ¬ b j (single i))
    (allRows : J b) : False := by
  have two (i j : V) (i0 : i ≠ 0) (j0 : j ≠ 0) (ij : i ≠ j)
      (hi : b i (single 0)) (hj : b j (single 0)) : False := by
    have ji := (allRows i 0 j i0 ij (Ne.symm j0)).resolve_left (oneWay i 0 i0 hi)
    have ij' := (allRows j 0 i j0 (Ne.symm ij) (Ne.symm i0)).resolve_left (oneWay j 0 j0 hj)
    exact oneWay i j ij ij' ji
  rcases allRows 0 1 2 (by decide) (by decide) (by decide) with h1 | h2
  · rcases allRows 0 2 3 (by decide) (by decide) (by decide) with h2 | h3
    · exact two 1 2 (by decide) (by decide) (by decide) h1 h2
    · exact two 1 3 (by decide) (by decide) (by decide) h1 h3
  · rcases allRows 0 1 3 (by decide) (by decide) (by decide) with h1 | h3
    · exact two 1 2 (by decide) (by decide) (by decide) h1 h2
    · exact two 2 3 (by decide) (by decide) (by decide) h2 h3

theorem extract (p : ¬a ∧ d) (pos : mono b) (pass : passes a d g b) :
    J b ↔ ¬g :=
  ⟨fun h hg => conflict (high p pos pass hg) h, low p pass⟩

#print axioms increasing
#print axioms pivots
#print axioms positive
#print axioms extract

end SixPairs
