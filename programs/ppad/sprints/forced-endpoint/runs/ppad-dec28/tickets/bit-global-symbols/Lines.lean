import Std

/- The finite sizes enter through placements and the implication from a
   full column to a one-to-one column, as specified in the companion note. -/
namespace GlobalLines

variable {A J : Type}
def Full (g : A → A) : Prop := ∀ v, ∃ a, g a = v
def Unique {T : Type} (g : A → T) : Prop := ∀ a b, g a = g b → a = b
def Places (d : A → J) (i : J) : Prop :=
  Unique d ∧ (∀ a, d a ≠ i) ∧ (∀ j, j ≠ i → ∃ a, d a = j)

variable (H : A → (J → A) → Prop) (L : A → J → J → A)

/-- All tuples of losing words must separate at some coordinate. -/
def Separates : Prop :=
  ∀ x : A → J → A, (∀ a, H a (x a)) → ∃ j, Full (fun a => x a j)

def Lines : Prop :=
  ∀ a j (x : J → A), (∀ i, i ≠ j → x i = L a j i) → H a x

def Thick : Prop := ∀ a i v, ∃ x y, H a x ∧ H a y ∧ x i ≠ v ∧ y i = x i ∧ x ≠ y

variable (count : ∀ g : A → A, Full g → Unique g)
  (pair : ∀ a : A, ∃ b, b ≠ a)
  (sep : Separates H) (line : Lines H L)

-- Fill each line's free slot by matching a different row there.
include count pair sep line in
theorem diagonal {d : A → J} {i : J} (pd : Places d i) :
    Full (fun a => L a (d a) i) := by
  classical
  let alt (a : A) := Classical.choose (pair a)
  let x := fun a j => if j = d a then L (alt a) (d (alt a)) j else L a (d a) j
  have hx (a : A) : H a (x a) :=
    line a (d a) _ fun j h => by simp [x,h]
  obtain ⟨j, hj⟩ := sep x hx
  by_cases h : j = i
  · subst j
    simpa only [x, show ∀ a, i ≠ d a from fun a => Ne.symm (pd.2.1 a), if_false] using hj
  · obtain ⟨a,ha⟩ := pd.2.2 j h
    have neq : alt a ≠ a := Classical.choose_spec (pair a)
    have off : j ≠ d (alt a) := fun he => neq (pd.1 _ _ (he.symm.trans ha.symm))
    have eq : x (alt a) j = x a j := by simp [x, off, ha]
    exact False.elim (neq (count _ hj _ _ eq))

-- Replace one line by an arbitrary losing word. All directions except
-- the omitted coordinate and the replaced direction can still be tied.
include count pair sep line in
theorem two_choices {d : A → J} {i : J} (pd : Places d i)
    (a : A) (x : J → A) (hx : H a x) :
    x i = L a (d a) i ∨ ∀ y, H a y → y i = x i → y (d a) = x (d a) := by
  classical
  by_cases h : x i = L a (d a) i
  · exact Or.inl h
  right
  have forced (w : J → A) (hw : H a w) (he : w i = x i) :
      ∃ f : A → A, Full f ∧ f a = w (d a) ∧ ∀ b, b ≠ a → f b = L b (d b) (d a) := by
    let z := fun b j => if b = a ∨ j = d b then w j else L b (d b) j
    have hz (b : A) : H b (z b) := by
      by_cases e : b = a
      · subst b
        simpa [z] using hw
      · exact line b (d b) _ fun j hj => by simp [z,e,hj]
    obtain ⟨j,hj⟩ := sep z hz
    have ne : j ≠ i := by
      intro e
      subst j
      obtain ⟨b,hb⟩ := hj (L a (d a) i)
      by_cases ba : b = a
      · subst b
        exact h (by simpa [z,he] using hb)
      · have off := Ne.symm (pd.2.1 b)
        have e' : L b (d b) i = L a (d a) i := by simpa [z,ba,off] using hb
        exact ba (count _ (diagonal H L count pair sep line pd) b a e')
    obtain ⟨b,hb⟩ := pd.2.2 j ne
    have ba : b = a := count _ hj b a (by simp [z,hb])
    subst b
    refine ⟨fun c => z c j,hj,by simp [z,hb],?_⟩
    intro c hc
    have off : j ≠ d c := fun e => hc (pd.1 _ _ (e.symm.trans hb.symm))
    simp [z,hc,off,hb]
  intro y hy he
  obtain ⟨f,hf,fa,fr⟩ := forced x hx rfl
  obtain ⟨g,hg,ga,gr⟩ := forced y hy he
  obtain ⟨b,hb⟩ := hf (g a)
  by_cases ba : b = a
  · subst b
    exact ga.symm.trans (hb.symm.trans fa)
  · exact False.elim (ba (count _ hg b a ((gr _ ba).trans ((fr _ ba).symm.trans hb))))

def Available (A J : Type) : Prop :=
  ∀ (i j : J), j ≠ i → ∀ a : A, ∃ d, Places d i ∧ d a = j

def SwapPlaces (A J : Type) : Prop :=
  ∀ (i j k : J), j ≠ i → k ≠ i → j ≠ k → ∀ a b : A, a ≠ b →
    ∃ d e, Places d i ∧ Places e i ∧ d a = j ∧ d b = k ∧ e a = k ∧ e b = j ∧
      ∀ c, c ≠ a → c ≠ b → d c = e c

include count pair sep line in
theorem impossible (a₀ : A) (j₀ : J)
    (one : Available A J) (two : SwapPlaces A J) (rich : Thick H) : False := by
  classical
  have nonconst (i j : J) (hj : j ≠ i) : ∃ k, k ≠ i ∧ L a₀ k i ≠ L a₀ j i := by
    obtain ⟨x,y,hx,hy,hn,hi,ne⟩ := rich a₀ i (L a₀ j i)
    have diff : ∃ k, y k ≠ x k := by
      apply Classical.byContradiction
      intro h
      exact ne (funext fun k => Eq.symm (Classical.byContradiction fun f => h ⟨k,f⟩))
    obtain ⟨k,hk⟩ := diff
    have ki : k ≠ i := by rintro rfl; exact hk hi
    obtain ⟨d,pd,hd⟩ := one i k ki a₀
    have h := two_choices H L count pair sep line pd a₀ x hx
    rw [hd] at h
    exact ⟨k,ki,fun e => hn ((h.resolve_right (fun bad => hk (bad y hy hi))).trans e)⟩
  have same (b : A) (i : J) (hi : i ≠ j₀) : L b j₀ i = L a₀ j₀ i := by
    by_cases eq : a₀ = b
    · rw [eq]
    obtain ⟨k,ki,hk⟩ := nonconst i j₀ (Ne.symm hi)
    have jk : j₀ ≠ k := by rintro rfl; exact hk rfl
    obtain ⟨d,e,pd,pe,da,db,ea,eb,rest⟩ := two i j₀ k (Ne.symm hi) ki jk a₀ b eq
    obtain ⟨c,hc⟩ := diagonal H L count pair sep line pe (L a₀ j₀ i)
    by_cases ca : c = a₀
    · subst c
      exact False.elim (hk (by simpa [ea] using hc))
    by_cases cb : c = b
    · subst c
      simpa [eb] using hc
    have eq' : L c (d c) i = L a₀ (d a₀) i := by rw [da,rest c ca cb]; exact hc
    exact False.elim (ca (count _ (diagonal H L count pair sep line pd) c a₀ eq'))
  have all (b : A) : H b (L a₀ j₀) := line _ _ _ (fun i hi => (same b i hi).symm)
  obtain ⟨i,full⟩ := sep (fun _ => L a₀ j₀) all
  obtain ⟨b,ne⟩ := pair a₀
  exact ne (count _ full b a₀ rfl)

#print axioms diagonal
#print axioms two_choices
#print axioms impossible

-- The diagonal condition also classifies missing sets without thickness.
def ByReply (i : J) : Prop :=
  ∀ a j k, j ≠ i → k ≠ i → L a j i = L a k i

def ByDirection (i : J) : Prop :=
  ∀ a b j k, j ≠ i → k ≠ i → j ≠ k → L a j i ≠ L b k i

include count pair sep line in
theorem modes (two : SwapPlaces A J) (i : J) :
    ByReply L i ∨ ByDirection L i := by
  classical
  by_cases u : ByReply L i
  · exact Or.inl u
  have vary : ∃ a j k, j ≠ i ∧ k ≠ i ∧ L a j i ≠ L a k i := by
    apply Classical.byContradiction
    intro no
    exact u fun a j k hj hk => Classical.byContradiction fun bad => no ⟨a,j,k,hj,hk,bad⟩
  obtain ⟨a₀,j₀,k₀,hj₀,hk₀,diff⟩ := vary
  have same (b : A) (i' : J) (hi : i' ≠ i) : L b i' i = L a₀ i' i := by
    by_cases eq : a₀ = b
    · rw [eq]
    have alt : ∃ k, k ≠ i ∧ L a₀ k i ≠ L a₀ i' i := by
      by_cases test : L a₀ j₀ i = L a₀ i' i
      · exact ⟨k₀, hk₀, fun bad => diff (test.trans bad.symm)⟩
      · exact ⟨j₀, hj₀, test⟩
    obtain ⟨k,ki,hk⟩ := alt
    have jk : i' ≠ k := by rintro rfl; exact hk rfl
    obtain ⟨d,e,pd,pe,da,db,ea,eb,rest⟩ := two i i' k hi ki jk a₀ b eq
    obtain ⟨c,hc⟩ := diagonal H L count pair sep line pe (L a₀ i' i)
    by_cases ca : c = a₀
    · subst c
      exact False.elim (hk (by simpa [ea] using hc))
    by_cases cb : c = b
    · subst c
      simpa [eb] using hc
    have eq' : L c (d c) i = L a₀ (d a₀) i := by rw [da,rest c ca cb]; exact hc
    exact False.elim (ca (count _ (diagonal H L count pair sep line pd) c a₀ eq'))
  right
  intro a b j k hj hk neq equal
  obtain ⟨c,ca⟩ := pair a
  obtain ⟨d,_,pd,_,da,dc,_⟩ := two i j k hj hk neq a c (Ne.symm ca)
  apply ca
  apply count _ (diagonal H L count pair sep line pd)
  change L c (d c) i = L a (d a) i
  rw [dc, da, equal, same c k hk, same b k hk]

-- A row differing in a reply-controlled column lies on that very line.
include count pair sep line in
theorem lies_on (one : Available A J) {i : J}
    (mode : ByReply L i) (a : A) (x : J → A) (hx : H a x)
    (l : J) (hl : l ≠ i) (miss : x i ≠ L a l i) :
    ∀ j, j ≠ i → x j = L a i j := by
  classical
  let y (j : J) := if j = i then x i else L a i j
  have hy : H a y := line a i _ fun j hj => by simp [y,hj]
  intro j hj
  obtain ⟨d,pd,da⟩ := one i j hj a
  have h := two_choices H L count pair sep line pd a x hx
  rw [da, mode a j l hj hl] at h
  have out := (h.resolve_left miss) y hy (by simp [y])
  simpa [y,hj] using out.symm

include count pair sep line in
theorem one_direction (one : Available A J) (a : A) {i j k : J}
    (ij : i ≠ j) (ki : k ≠ i) (kj : k ≠ j)
    (mi : ByDirection L i) (mj : ByDirection L j) : False := by
  classical
  let x := L a k
  let y := fun z => if z = i then x i else L a i z
  have hx : H a x := line a k _ fun _ _ => rfl
  have hy : H a y := line a i _ fun z hz => by simp [y,hz]
  obtain ⟨d,pd,da⟩ := one i j (Ne.symm ij) a
  have h := two_choices H L count pair sep line pd a x hx
  rw [da] at h
  have out := (h.resolve_left (mi a a k j ki (Ne.symm ij) kj)) y hy (by simp [y])
  exact mj a a i k ij kj (Ne.symm ki) (by simpa [y,x,Ne.symm ij] using out)

#print axioms modes
#print axioms lies_on
#print axioms one_direction
end GlobalLines
