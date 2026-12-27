import Std

/- One coordinate of two local maps. A failure set is indexed by Alice's bit
   on a disagreement. No bound or oracle for computing that set is used. -/
namespace ListPort

abbrev Word (I : Type) := I → Bool
abbrev Bad (I : Type) := Bool → Word I → Prop
variable {I M : Type}

def read (a : I → M) (b : I → M → Bool) : Word I := fun i => b i (a i)

def Sound (B : Bad I) (p : (I → M) → Bool) (q : (I → M → Bool) → Bool) :=
  ∀ a b, B (p a) (read a b) → q b = p a

def Live (B : Bad I) := ∀ s, ∃ x, B s x

theorem joint (a c : I → M) (x y : Word I)
    (h : ∀ i, a i = c i → x i = y i) :
    ∃ b, read a b = x ∧ read c b = y := by
  classical
  refine ⟨fun i j => if a i = j then x i else y i, ?_, ?_⟩
  · funext i
    simp [read]
  · funext i
    simp only [read]
    split
    · exact h i ‹_›
    · rfl

def Link (B : Bad I) (p : (I → M) → Bool) :=
  ∀ (a c : I → M) (x y : Word I), B true x → B false y →
    (∀ i, a i = c i → x i = y i) → p a = p c

theorem link_iff {B : Bad I} {p : (I → M) → Bool} :
    (∃ q, Sound B p q) ↔ Link B p := by
  classical
  constructor
  · rintro ⟨q,h⟩ a c x y hx hy he
    by_cases e : p a = p c
    · exact e
    cases ha : p a <;> cases hc : p c
    · rfl
    · obtain ⟨b,h1,h2⟩ := joint c a x y (fun i hi => he i hi.symm)
      rw [← h c b (by rwa [hc,h1]), ← h a b (by rwa [ha,h2])] at e
      exact (e rfl).elim
    · obtain ⟨b,h1,h2⟩ := joint a c x y he
      rw [← h a b (by rwa [ha,h1]), ← h c b (by rwa [hc,h2])] at e
      exact (e rfl).elim
    · rfl
  · intro h
    refine ⟨fun b => if ∃ c, p c = true ∧ B true (read c b) then true else false, ?_⟩
    intro a b ha
    simp only
    split
    · next ht =>
      obtain ⟨c,hc,hb⟩ := ht
      cases hp : p a
      · rw [hp] at ha
        exact hc.symm.trans (h c a _ _ hb ha (fun i hi => congrArg (b i) hi)) |>.trans hp
      · rfl
    · next hf =>
      cases hp : p a
      · rfl
      · rw [hp] at ha
        exact (hf ⟨a,hp,ha⟩).elim

theorem large {B : Bad I} {p : (I → M) → Bool}
    (three : ∀ u v : M, ∃ w, u ≠ w ∧ v ≠ w)
    (live : Live B) (link : Link B p) (a c : I → M) : p a = p c := by
  obtain ⟨x,hx⟩ := live true
  obtain ⟨y,hy⟩ := live false
  have aux (i : I) := three (a i) (c i)
  let w := fun i => Classical.choose (aux i)
  have hw (i : I) : a i ≠ w i ∧ c i ≠ w i := Classical.choose_spec (aux i)
  exact (link a w x y hx hy (fun i e => ((hw i).1 e).elim)).trans
    (link c w x y hx hy (fun i e => ((hw i).2 e).elim)).symm

def flip (a : Word I) : Word I := fun i => !(a i)
def Opp (B : Bad I) (i : I) :=
  ∀ x y, B true x → B false y → x i ≠ y i

variable {B : Bad I} {p : Word I → Bool}

theorem antipodal (live : Live B) (h : Link B p) (a : Word I) : p a = p (flip a) := by
  obtain ⟨x,hx⟩ := live true
  obtain ⟨y,hy⟩ := live false
  apply h a (flip a) x y hx hy
  intro i e
  simp [flip] at e

theorem restrictOpp (live : Live B) (h : Link B p) (a c : Word I)
    (agree : ∀ i, Opp B i → a i = c i)
    (l : List I) (out : ∀ i, i ∉ l → a i = c i) : p a = p c := by
  classical
  induction l generalizing a with
  | nil => exact congrArg p (funext (fun i => out i (by simp)))
  | cons i l ih =>
    let w := fun j => if j = i then c j else a j
    have step : p a = p w := by
      by_cases e : a i = c i
      · apply congrArg p
        funext j
        by_cases hj : j = i <;> simp [w,hj,e]
      have hn : ¬ Opp B i := fun t => e (agree i t)
      unfold Opp at hn
      simp only [Classical.not_forall, not_imp] at hn
      obtain ⟨x,y,hx,hy,eq⟩ := hn
      apply Eq.trans _ (antipodal live h w).symm
      apply h a (flip w) x y hx hy
      intro j he
      by_cases ej : j = i
      · exact ej.symm ▸ Classical.byContradiction eq
      · simp [flip,w,ej] at he
    apply step.trans
    refine ih w ?_ ?_
    · intro j hj
      simp [w,agree j hj]
    · intro j hj
      by_cases ej : j = i
      · simp [w,ej]
      · simp [w,ej,out j (by simp [ej,hj])]

/-- Factorization plus antipodal invariance characterizes allowable row bits. -/
theorem binary_iff (live : Live B) (allI : List I) (full : ∀ i, i ∈ allI) :
    (∃ q, Sound B p q) ↔
    (∀ a, p a = p (flip a)) ∧
    (∀ a c, (∀ i, Opp B i → a i = c i) → p a = p c) := by
  rw [link_iff]
  constructor
  · intro h
    exact ⟨antipodal live h,fun a c ag =>
      restrictOpp live h a c ag allI (fun i hn => (hn (full i)).elim)⟩
  · rintro ⟨hf,hc⟩ a c x y hx hy he
    refine Eq.trans (hc a (flip c) ?_) (hf c).symm
    intro i hi
    have hn : a i ≠ c i := fun e => hi x y hx hy (he i e)
    unfold flip
    cases ea : a i <;> cases ec : c i <;> simp [ea,ec] at hn ⊢

/-- A common solution to the pair constraints forces agreement at the identity table. -/
theorem identity (live : Live B) (allI : List I) (full : ∀ i, i ∈ allI)
    {q} (hs : Sound B p q) (z : Word I)
    (hz : ∀ x, B true x → ∀ i j, Opp B i → Opp B j →
      (z i = z j ↔ x i = x j)) :
    q (fun _ u => u) = p z := by
  classical
  obtain ⟨hf,hc⟩ := (binary_iff (p := p) live allI full).mp ⟨q,hs⟩
  obtain ⟨x,hx⟩ := live true
  obtain ⟨y,hy⟩ := live false
  have pxy : p x = p y := by
    refine Eq.trans (hc x (flip y) ?_) (hf y).symm
    intro i hi
    have hn := hi x y hx hy
    unfold flip
    cases ex : x i <;> cases ey : y i <;> simp [ex,ey] at hn ⊢
  have pzx : p z = p x := by
    by_cases e : ∀ i, Opp B i → z i = x i
    · exact hc z x e
    simp only [Classical.not_forall, not_imp] at e
    obtain ⟨i,hi,ne⟩ := e
    refine Eq.trans (hc z (flip x) ?_) (hf x).symm
    intro j hj
    have eq := hz x hx i j hi hj
    unfold flip
    cases ez : z i <;> cases ex : x i <;> cases ez' : z j <;> cases ex' : x j <;>
      simp [ez,ex,ez',ex'] at eq ne ⊢
  cases hp : p z
  · have py := pxy.symm.trans (pzx.symm.trans hp)
    exact (hs y _ (by rw [py]; exact hy)).trans py
  · have px := pzx.symm.trans hp
    exact (hs x _ (by rw [px]; exact hx)).trans px

/-- Two coordinates cannot suffice if neither sign at either coordinate covers. -/
theorem two {F : Bool → Bad I} {P : Bool → Word I → Bool}
    {Q : Bool → (I → Bool → Bool) → Bool}
    (live : ∀ k, Live (F k)) (hs : ∀ k, Sound (F k) (P k) (Q k))
    (a : Word I) : ∃ b, ∀ k, Q k b = P k a := by
  obtain ⟨x,hx⟩ := live false (P false a)
  obtain ⟨y,hy⟩ := live true (P true a)
  obtain ⟨b,h1,h2⟩ := joint a (flip a) x y (by intro i e; simp [flip] at e)
  have hp := antipodal (live true) (link_iff.mp (show ∃ q, Sound (F true) (P true) q from ⟨_,hs true⟩)) a
  refine ⟨b,?_⟩
  intro k
  cases k
  · exact hs false a b (by rwa [h1])
  · rw [hp]
    exact hs true (flip a) b (by rwa [h2,← hp])

#print axioms link_iff
#print axioms large
#print axioms binary_iff
#print axioms identity
#print axioms two
end ListPort
